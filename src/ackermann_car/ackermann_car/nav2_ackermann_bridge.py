"""
把 Nav2 输出的 /cmd_vel (Twist) 转换为 /ackermann_cmd (AckermannDrive)
转换公式：steering_angle = atan(L * omega / v)
"""

import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from ackermann_msgs.msg import AckermannDrive

class Nav2AckermannBridge(Node):
    def __init__(self):
        super().__init__('nav2_ackermann_bridge')

        self.declare_parameter('wheelbase', 0.30)
        self.L = self.get_parameter('wheelbase').value

        self.sub = self.create_subscription(
            Twist, '/cmd_vel', self.cmd_vel_cb, 10)
        self.pub = self.create_publisher(
            AckermannDrive, '/ackermann_cmd', 10)
        
    def cmd_vel_cb(self, msg: Twist):
        v = msg.linear.x
        omega = msg.angular.z

        if abs(v) < 1e-6:
            delta = 0.0
        else:
            # 自行车模型： omega = v *tan(delta) / L
            delta = math.atan(self.L * omega / v)
            delta = max(-0.7, min(0.7, delta))

        out = AckermannDrive()
        out.speed = v
        out.steering_angle = delta
        self.pub.publish(out)
def main():
    rclpy.init()
    node = Nav2AckermannBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()

if __name__ == '__main__':
    main()
