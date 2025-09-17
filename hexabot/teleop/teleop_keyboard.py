import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import termios
import tty

class TeleopKeyboard(Node):
    def __init__(self):
        super().__init__('teleop_keyboard')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.get_logger().info("Teleop Keyboard started. Use W/A/S/D/X keys + ENTER to move.")

    def get_key(self):
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

    def run(self):
        twist = Twist()
        while rclpy.ok():
            key = self.get_key()
            if key == 'w':
                twist.linear.x = 0.5
                twist.angular.z = 0.0
            elif key == 's':
                twist.linear.x = -0.5
                twist.angular.z = 0.0
            elif key == 'a':
                twist.linear.x = 0.0
                twist.angular.z = 0.5
            elif key == 'd':
                twist.linear.x = 0.0
                twist.angular.z = -0.5
            elif key == 'x':
                twist.linear.x = 0.0
                twist.angular.z = 0.0
            else:
                continue

            self.publisher_.publish(twist)
            self.get_logger().info(f"Published: {twist.linear.x}, {twist.angular.z}")
def main(args=None):
    rclpy.init(args=args)
    node = TeleopKeyboard()
    try:
        node.run()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

