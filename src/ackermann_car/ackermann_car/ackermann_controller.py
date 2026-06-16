
import rclpy
from rclpy.node import Node
import math
from ackermann_msgs.msg import AckermannDrive
from std_msgs.msg import Float64MultiArray


class AckermannController(Node):

    def __init__(self):
        super().__init__("ackermann_controller")

        # 参数声明
        self.declare_parameter('wheelbase', 0.30)
        self.declare_parameter('track_width', 0.28)
        self.declare_parameter('wheel_radius', 0.05)
        self.declare_parameter('max_steer', 0.70)

        self.L = self.get_parameter('wheelbase').value
        self.d = self.get_parameter('track_width').value
        self.r = self.get_parameter('wheel_radius').value
        self.max_steer = self.get_parameter('max_steer').value

        self.get_logger().info(
            f'阿克曼控制器启动 | 轴距={self.L}m 轮距={self.d}m '
            f'轮径={self.r}m 最大转角={math.degrees(self.max_steer):.1f}°'
        )

        # 订阅 /ackermann_cmd
        self.sub = self.create_subscription(
            AckermannDrive, '/ackermann_cmd', self.ackermann_callback, 10
        )

        # 发布转向角 → front_steer_controller
        # joints 顺序：[front_left_steer_joint, front_right_steer_joint]
        self.steer_pub = self.create_publisher(
            Float64MultiArray, '/front_steer_controller/commands', 10
        )

        # 发布轮速 → wheel_velocity_controller
        # joints 顺序（来自 ros2_control.yaml）：
        #   [front_left_wheel_joint, front_right_wheel_joint,
        #    rear_left_wheel_joint,  rear_right_wheel_joint]
        self.wheel_pub = self.create_publisher(
            Float64MultiArray, '/wheel_velocity_controller/commands', 10
        )

        # Watchdog：超过 WATCHDOG_TIMEOUT 秒没收到指令则停车
        self.last_cmd_time = self.get_clock().now()
        self.watchdog_timer = self.create_timer(0.1, self.watchdog_callback)
        self.WATCHDOG_TIMEOUT = 0.5

    # ----------------------------------------------------------
    # 主回调
    # ----------------------------------------------------------
    def ackermann_callback(self, msg: AckermannDrive):
        try:
            self.last_cmd_time = self.get_clock().now()

            delta_ref = msg.steering_angle
            speed = msg.speed

            # 转向角限幅
            delta_ref = max(-self.max_steer, min(self.max_steer, delta_ref))

            # 阿克曼转角解算 → 左/右前轮转角
            delta_left, delta_right = self.compute_steering_angles(delta_ref)

            # 后轮差速解算（驱动轮）
            omega_l, omega_r = self.compute_wheel_velocities(speed, delta_ref)

            # --- 发布转向角指令 [左前, 右前] ---
            steers_msg = Float64MultiArray()
            steers_msg.data = [delta_left, delta_right]
            self.steer_pub.publish(steers_msg)

            # --- 发布轮速指令 [fl, fr, rl, rr] ---
            # [修正1] 前轮转向关节不需要驱动速度，设为 0.0
            #         若你的 wheel_velocity_controller 只包含后轮，
            #         则改为 data = [omega_rl, omega_rr]
            wheel_msg = Float64MultiArray()
            wheel_msg.data = [omega_l, omega_r, omega_l, omega_r]
            self.wheel_pub.publish(wheel_msg)

        except Exception as e:
            self.get_logger().error(f"控制器异常: {str(e)}")

    # ----------------------------------------------------------
    # 阿克曼转角解算
    # ----------------------------------------------------------
    def compute_steering_angles(self, delta_ref: float):
        """
        以等效单前轮转角为基准，解算左右前轮的实际转角。

        左转 (delta_ref > 0)：
          左轮是内轮（转角大），右轮是外轮（转角小）
        右转 (delta_ref < 0)：
          右轮是内轮（转角绝对值大），左轮是外轮
        """
        if abs(delta_ref) < 0.001:
            return 0.0, 0.0

        L = self.L
        d = self.d
        angle_abs = abs(delta_ref)

        # 等效单前轮对应的转弯半径
        R = L / math.tan(angle_abs)

        # 内/外侧轮转弯半径（最小 0.01m 防除零）
        R_inner = max(R - d / 2.0, 0.01)
        R_outer = R + d / 2.0

        # 内/外侧轮转角
        delta_inner = min(math.atan(L / R_inner), self.max_steer)
        delta_outer = min(math.atan(L / R_outer), self.max_steer)

        if delta_ref > 0:
            # 左转：左前轮内轮，右前轮外轮
            return delta_inner, delta_outer
        else:
            # 右转：左前轮外轮（负值小），右前轮内轮（负值大）
            return -delta_outer, -delta_inner

    # ----------------------------------------------------------
    # 后轮差速解算
    # ----------------------------------------------------------
    def compute_wheel_velocities(self, speed: float, delta_ref: float):
        """
        返回（后左轮角速度, 后右轮角速度），单位 rad/s。

        直线行驶：两后轮角速度相同 = speed / r
        转弯：内侧后轮慢，外侧后轮快
        """
        if abs(speed) < 1e-6:
            return 0.0, 0.0

        if abs(delta_ref) < 1e-6:
            omega = speed / self.r
            return omega, omega

        L, d, r = self.L, self.d, self.r

        # 后轴中心转弯半径
        R = L / math.tan(abs(delta_ref))

        # 后轮内/外侧线速度（按转弯半径比例分配）
        v_inner = speed * (R - d / 2.0) / R
        v_outer = speed * (R + d / 2.0) / R

        omega_inner = v_inner / r
        omega_outer = v_outer / r

        if delta_ref > 0:
            # 左转：左后轮是内轮（慢），右后轮是外轮（快）
            return omega_inner, omega_outer
        else:
            # 右转：左后轮是外轮（快），右后轮是内轮（慢）
            return omega_outer, omega_inner

    # ----------------------------------------------------------
    # Watchdog：超时停车
    # ----------------------------------------------------------
    def watchdog_callback(self):
        elapsed = (self.get_clock().now() - self.last_cmd_time).nanoseconds / 1e9
        if elapsed > self.WATCHDOG_TIMEOUT:
            self.steer_pub.publish(Float64MultiArray(data=[0.0, 0.0]))
            self.wheel_pub.publish(Float64MultiArray(data=[0.0, 0.0, 0.0, 0.0]))


def main(args=None):
    rclpy.init(args=args)
    node = AckermannController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()


if __name__ == '__main__':
    main()
