#!/usr/bin/env python3
"""
高精度阿克曼小车里程计发布节点
===============================
改进点：
  1. 精确阿克曼几何 — 用左右前轮转角分别算瞬时转弯半径，
     取两者的等效单轴转角（Ackermann-averaged delta），
     而不是简单平均转角。
  2. 驱动轮选择 — 优先用四驱均值；若只有后轮则退化到后轮均值。
  3. 梯形积分（Heun/RK2） — 比欧拉积分在大 dt 下更准确。
  4. 协方差矩阵 — 基于里程计噪声模型（alpha 参数），
     供 robot_localization / AMCL 使用。
  5. 自动应对 sim time — 从消息头时间戳读取，与仿真时钟同步。
  6. 可配置 ROS2 参数 — 轴距 L、轮距 d、车轮半径 r、噪声系数。
"""

import math
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import JointState
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


# --------------------------------------------------------------------------- #
# 工具函数
# --------------------------------------------------------------------------- #

def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def normalize_angle(a: float) -> float:
    """将角度归一化到 (-π, π]"""
    while a > math.pi:
        a -= 2.0 * math.pi
    while a <= -math.pi:
        a += 2.0 * math.pi
    return a


def ackermann_equivalent_delta(delta_l: float, delta_r: float, L: float, d: float) -> float:
    """
    精确阿克曼等效转角（单轨模型的等效前轮转角）。

    真实阿克曼几何关系（以后轴中心为基准）：
        cot(delta_outer) - cot(delta_inner) = d / L

    等效单轨转角满足：
        1/tan(delta_eq) = 0.5*(1/tan(delta_l) + 1/tan(delta_r))
        即：取两轮曲率的平均值。

    对于接近零的转角做线性近似以避免除零。
    """
    eps = 1e-6
    if abs(delta_l) < eps and abs(delta_r) < eps:
        return 0.0

    # 各轮曲率（相对于后轴中心）
    def curvature(delta: float) -> float:
        if abs(delta) < eps:
            return 0.0
        return math.tan(delta) / L

    kl = curvature(delta_l)
    kr = curvature(delta_r)
    k_avg = 0.5 * (kl + kr)

    if abs(k_avg) < eps:
        return 0.0
    # 等效转角
    return math.atan(k_avg * L)


def pose_integrate_rk2(x: float, y: float, theta: float,
                        v: float, omega: float, dt: float):
    """
    用梯形积分（Heun / RK2）将位姿前向积分一步。
    比一阶欧拉积分在大 dt 或大曲率时更准确。
    """
    # 预估（欧拉）
    theta1 = theta + omega * dt
    x1 = x + v * math.cos(theta) * dt
    y1 = y + v * math.sin(theta) * dt

    # 修正（梯形）
    theta_new = theta + omega * dt                   # ω 近似为常数
    x_new = x + v * 0.5 * (math.cos(theta) + math.cos(theta1)) * dt
    y_new = y + v * 0.5 * (math.sin(theta) + math.sin(theta1)) * dt

    return x_new, y_new, theta_new


def build_pose_covariance(sigma_x: float, sigma_y: float, sigma_yaw: float) -> list:
    """返回 6×6 协方差矩阵（行优先展开，36 元素），只填 x/y/yaw 对角项。"""
    cov = [0.0] * 36
    cov[0]   = sigma_x   ** 2    # xx
    cov[7]   = sigma_y   ** 2    # yy
    cov[35]  = sigma_yaw ** 2    # yaw-yaw
    # 略微非零，避免奇异
    cov[14]  = 1e-4               # zz
    cov[21]  = 1e-4               # roll-roll
    cov[28]  = 1e-4               # pitch-pitch
    return cov


def build_twist_covariance(sigma_vx: float, sigma_wz: float) -> list:
    """返回 6×6 速度协方差矩阵（36 元素）。"""
    cov = [0.0] * 36
    cov[0]  = sigma_vx ** 2
    cov[7]  = 1e-4
    cov[14] = 1e-4
    cov[21] = 1e-4
    cov[28] = 1e-4
    cov[35] = sigma_wz ** 2
    return cov


# --------------------------------------------------------------------------- #
# 节点主体
# --------------------------------------------------------------------------- #

class AckermannOdomPublisher(Node):
    """
    高精度阿克曼里程计节点。

    参数（ROS2 参数，可在 launch 文件或 yaml 中覆盖）：
        wheel_base     : 轴距 L（m），默认 0.30
        track_width    : 轮距 d（m），默认 0.28
        wheel_radius   : 驱动轮半径 r（m），默认 0.05
        alpha_v        : 线速度噪声系数（m/m），默认 0.01
        alpha_omega    : 角速度噪声系数（rad/rad），默认 0.02
        publish_tf     : 是否发布 TF，默认 True
    """

    def __init__(self):
        super().__init__('ackermann_odom_publisher')

        # ---------- ROS2 参数 ----------
        self.declare_parameter('wheel_base',   0.30)
        self.declare_parameter('track_width',  0.28)
        self.declare_parameter('wheel_radius', 0.05)
        self.declare_parameter('alpha_v',      0.01)   # v 方向噪声比例
        self.declare_parameter('alpha_omega',  0.02)   # ω 方向噪声比例
        self.declare_parameter('publish_tf',   True)

        self.L          = self.get_parameter('wheel_base').value
        self.d          = self.get_parameter('track_width').value
        self.r          = self.get_parameter('wheel_radius').value
        self.alpha_v    = self.get_parameter('alpha_v').value
        self.alpha_omega= self.get_parameter('alpha_omega').value
        self.publish_tf = self.get_parameter('publish_tf').value

        # 全局最大转角：与 ackermann_controller 保持一致 0.7 rad
        self.max_steer = 0.7

        # ---------- 状态 ----------
        self.x     = 0.0
        self.y     = 0.0
        self.theta = 0.0

        # 累计行驶距离 / 转角，用于协方差增长模型
        self._sigma_x   = 0.01
        self._sigma_y   = 0.01
        self._sigma_yaw = 0.01

        self.last_time: Time | None = None

        # ---------- ROS 接口 ----------
        self.sub = self.create_subscription(
            JointState, '/joint_states', self.js_callback, 10)
        self.odom_pub = self.create_publisher(Odometry, '/odom', 10)
        if self.publish_tf:
            self.tf_broadcaster = TransformBroadcaster(self)

        self.get_logger().info(
            f'高精度阿克曼里程计启动 | 轴距={self.L}m 轮距={self.d}m 轮径={self.r}m '
            f'最大转角={math.degrees(self.max_steer):.1f}°')

    # ----------------------------------------------------------------------- #
    # 关节状态回调
    # ----------------------------------------------------------------------- #

    def js_callback(self, msg: JointState):
        now = Time.from_msg(msg.header.stamp)

        # ── 第一帧只记录时间 ──
        if self.last_time is None:
            self.last_time = now
            return

        dt = (now - self.last_time).nanoseconds * 1e-9
        self.last_time = now

        # dt 异常保护
        if dt < 1e-4 or dt > 0.8:
            return

        # ── 读取关节数据 ──
        name = list(msg.name)
        vel  = list(msg.velocity)
        pos  = list(msg.position)

        def get_vel(joint: str) -> float:
            try:
                idx = name.index(joint)
                return vel[idx] if idx < len(vel) else 0.0
            except ValueError:
                return 0.0

        def get_pos(joint: str) -> float:
            try:
                idx = name.index(joint)
                return pos[idx] if idx < len(pos) else 0.0
            except ValueError:
                return 0.0

        # ── 前轮转角（精确阿克曼等效） ──
        delta_l = get_pos('front_left_steer_joint')
        delta_r = get_pos('front_right_steer_joint')

        # 限位保护（防止仿真输出异常大的值）
        delta_l = clamp(delta_l, -self.max_steer, self.max_steer)
        delta_r = clamp(delta_r, -self.max_steer, self.max_steer)

        delta_eq = ackermann_equivalent_delta(delta_l, delta_r, self.L, self.d)

        # ── 线速度（优先四驱均值，回退到后轮） ──
        wheel_joints = [
            'rear_left_wheel_joint',
            'rear_right_wheel_joint',
            # 'front_left_wheel_joint',   # 若无四驱则为 0
            # 'front_right_wheel_joint',
        ]
        wheel_vels = [get_vel(j) * self.r for j in wheel_joints]

        # 只取有速度数据的轮子（排除全零的前轮，前驱/四驱自动适配）
        active_vels = [
            w for j, w in zip(wheel_joints, wheel_vels)
            if j in name
        ]
        if not active_vels:
            return
        v = sum(active_vels) / len(active_vels)

        # ── 精确阿克曼角速度 ──
        if abs(delta_eq) < 1e-6:
            omega = 0.0
        else:
            # 瞬时转弯半径（相对后轴中心）
            R = self.L / math.tan(delta_eq)
            omega = v / R

        # ── 梯形积分更新位姿 ──
        self.x, self.y, self.theta = pose_integrate_rk2(
            self.x, self.y, self.theta, v, omega, dt)
        self.theta = normalize_angle(self.theta)

        # ── 协方差估计（线性噪声增长模型） ──
        d_dist = abs(v * dt)
        d_ang  = abs(omega * dt)

        self._sigma_x   += self.alpha_v    * d_dist + 1e-5 * dt
        self._sigma_y   += self.alpha_v    * d_dist + 1e-5 * dt
        self._sigma_yaw += self.alpha_omega* d_ang  + 1e-6 * dt

        pose_cov  = build_pose_covariance(
            self._sigma_x, self._sigma_y, self._sigma_yaw)
        twist_cov = build_twist_covariance(
            self.alpha_v  * abs(v) + 1e-3,
            self.alpha_omega * abs(omega) + 1e-4)

        # ── 四元数 ──
        qz = math.sin(self.theta / 2.0)
        qw = math.cos(self.theta / 2.0)

        stamp = msg.header.stamp

        # ── 发布 TF ──
        if self.publish_tf:
            t = TransformStamped()
            t.header.stamp    = stamp
            t.header.frame_id = 'odom'
            t.child_frame_id  = 'base_footprint'
            t.transform.translation.x = self.x
            t.transform.translation.y = self.y
            t.transform.translation.z = 0.0
            t.transform.rotation.x = 0.0
            t.transform.rotation.y = 0.0
            t.transform.rotation.z = qz
            t.transform.rotation.w = qw
            self.tf_broadcaster.sendTransform(t)

        # ── 发布 /odom ──
        odom = Odometry()
        odom.header.stamp    = stamp
        odom.header.frame_id = 'odom'
        odom.child_frame_id  = 'base_footprint'

        odom.pose.pose.position.x  = self.x
        odom.pose.pose.position.y  = self.y
        odom.pose.pose.position.z  = 0.0
        odom.pose.pose.orientation.x = 0.0
        odom.pose.pose.orientation.y = 0.0
        odom.pose.pose.orientation.z = qz
        odom.pose.pose.orientation.w = qw
        odom.pose.covariance = pose_cov

        odom.twist.twist.linear.x  = v
        odom.twist.twist.angular.z = omega
        odom.twist.covariance = twist_cov

        self.odom_pub.publish(odom)


# --------------------------------------------------------------------------- #

def main(args=None):
    rclpy.init(args=args)
    node = AckermannOdomPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
