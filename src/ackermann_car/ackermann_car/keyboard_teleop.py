import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Joy
from ackermann_msgs.msg import AckermannDrive

import math


class AckermannJoy(Node):

    def __init__(self):

        super().__init__("ackermann_joy")

        # 发布 Ackermann 控制
        self.pub = self.create_publisher(
            AckermannDrive,
            "/ackermann_cmd",
            10
        )

        # 订阅手柄
        self.sub = self.create_subscription(
            Joy,
            "/joy",
            self.joy_callback,
            10
        )

        # ================= 参数 =================

        # 最大速度
        self.max_speed = 0.15

        # 最大转向角
        self.max_steer = 0.45

        # 摇杆死区
        self.deadzone = 0.08

        # 平滑参数
        self.speed_smooth = 0.08
        self.steer_smooth = 0.15

        # 当前值
        self.current_speed = 0.0
        self.current_steer = 0.0

        # 目标值
        self.target_speed = 0.0
        self.target_steer = 0.0

        # 定时发布
        self.create_timer(0.02, self.control_loop)

        self.get_logger().info("Ackermann 手柄控制已启动")

    # ==================================================
    # 手柄回调
    # ==================================================

    def joy_callback(self, msg):

        # 左摇杆：
        # axes[1] 上下
        # axes[0] 左右

        speed_axis = msg.axes[1]
        steer_axis = msg.axes[0]

        # 死区处理
        if abs(speed_axis) < self.deadzone:
            speed_axis = 0.0

        if abs(steer_axis) < self.deadzone:
            steer_axis = 0.0

        # 目标速度
        self.target_speed = -speed_axis * self.max_speed

        # 目标转向
        self.target_steer = steer_axis * self.max_steer

        # A键急停（通常 buttons[0]）
        if msg.buttons[0] == 1:

            self.target_speed = 0.0
            self.target_steer = 0.0

    # ==================================================
    # 平滑控制循环
    # ==================================================

    def control_loop(self):

        # 速度平滑
        self.current_speed += (
            self.target_speed - self.current_speed
        ) * self.speed_smooth

        # 转向平滑
        self.current_steer += (
            self.target_steer - self.current_steer
        ) * self.steer_smooth

        # 防止极小值抖动
        if abs(self.current_speed) < 0.001:
            self.current_speed = 0.0

        if abs(self.current_steer) < 0.001:
            self.current_steer = 0.0

        # 发布
        msg = AckermannDrive()

        msg.speed = float(self.current_speed)

        msg.steering_angle = float(self.current_steer)

        self.pub.publish(msg)

        # 控制台显示
        print(
            f"\r速度: {msg.speed:.2f} | 转向: {msg.steering_angle:.2f}",
            end=""
        )


def main():

    rclpy.init()

    node = AckermannJoy()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()