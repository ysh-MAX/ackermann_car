import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from ackermann_msgs.msg import AckermannDrive

class TwistToAckermann(Node):
    def __init__(self):
        super().__init__('twist_to_ackermann')
        self.declare_parameter('wheelbase', 0.30)
        self.L = self.get_parameter('wheelbase').value

        self.sub = self.create_subscription(Twist, '/cmd_vel', self.callback, 10)
        self.pub = self.create_publisher(AckermannDrive, '/ackermann_cmd', 10)

    def callback(self, msg: Twist):
        v = msg.linear.x
        omega = msg.angular.z

        ack = AckermannDrive()
        ack.speed = v

        # Twist 的角速度转换为阿克曼前轮转角
        # omega = v / R,  R = L / tan(delta)
        # => delta = atan(L * omega / v)

        if abs(v) > 0.001:
            ack.steering_angle = math.atan(self.L * omega / v)
        else:
            ack.steering_angle = 0.0

        self.pub.publish(ack)

def main(args=None):
    rclpy.init(args=args)
    node = TwistToAckermann()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()


if __name__ == '__main__':
    main()