import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import RPi.GPIO as GPIO

# Motor A pins
MOTOR_LEFT_DIR1 = 17
MOTOR_LEFT_DIR2 = 27
MOTOR_LEFT_PWM = 22

# Motor B pins
MOTOR_RIGHT_DIR1 = 23
MOTOR_RIGHT_DIR2 = 24
MOTOR_RIGHT_PWM = 25


class MotorController(Node):
    def __init__(self):
        super().__init__('motor_controller')
        self.subscription = self.create_subscription(
            Twist,
            'cmd_vel',
            self.listener_callback,
            10
        )

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(MOTOR_LEFT_DIR1, GPIO.OUT)
        GPIO.setup(MOTOR_LEFT_DIR2, GPIO.OUT)
        GPIO.setup(MOTOR_LEFT_PWM, GPIO.OUT)
        GPIO.setup(MOTOR_RIGHT_DIR1, GPIO.OUT)
        GPIO.setup(MOTOR_RIGHT_DIR2, GPIO.OUT)
        GPIO.setup(MOTOR_RIGHT_PWM, GPIO.OUT)

        self.left_pwm = GPIO.PWM(MOTOR_LEFT_PWM, 100)
        self.right_pwm = GPIO.PWM(MOTOR_RIGHT_PWM, 100)
        self.left_pwm.start(0)
        self.right_pwm.start(0)

    def listener_callback(self, msg):
        linear = msg.linear.x
        angular = msg.angular.z

        if linear > 0:
            self.move_forward()
        elif linear < 0:
            self.move_backward()
        elif angular > 0:
            self.turn_left()
        elif angular < 0:
            self.turn_right()
        else:
            self.stop()

    def move_forward(self):
        GPIO.output(MOTOR_LEFT_DIR1, GPIO.HIGH)
        GPIO.output(MOTOR_LEFT_DIR2, GPIO.LOW)
        GPIO.output(MOTOR_RIGHT_DIR1, GPIO.HIGH)
        GPIO.output(MOTOR_RIGHT_DIR2, GPIO.LOW)
        self.left_pwm.ChangeDutyCycle(70)
        self.right_pwm.ChangeDutyCycle(70)

    def move_backward(self):
        GPIO.output(MOTOR_LEFT_DIR1, GPIO.LOW)
        GPIO.output(MOTOR_LEFT_DIR2, GPIO.HIGH)
        GPIO.output(MOTOR_RIGHT_DIR1, GPIO.LOW)
        GPIO.output(MOTOR_RIGHT_DIR2, GPIO.HIGH)
        self.left_pwm.ChangeDutyCycle(70)
        self.right_pwm.ChangeDutyCycle(70)

    def turn_left(self):
        GPIO.output(MOTOR_LEFT_DIR1, GPIO.LOW)
        GPIO.output(MOTOR_LEFT_DIR2, GPIO.HIGH)
        GPIO.output(MOTOR_RIGHT_DIR1, GPIO.HIGH)
        GPIO.output(MOTOR_RIGHT_DIR2, GPIO.LOW)
        self.left_pwm.ChangeDutyCycle(50)
        self.right_pwm.ChangeDutyCycle(50)

    def turn_right(self):
        GPIO.output(MOTOR_LEFT_DIR1, GPIO.HIGH)
        GPIO.output(MOTOR_LEFT_DIR2, GPIO.LOW)
        GPIO.output(MOTOR_RIGHT_DIR1, GPIO.LOW)
        GPIO.output(MOTOR_RIGHT_DIR2, GPIO.HIGH)
        self.left_pwm.ChangeDutyCycle(50)
        self.right_pwm.ChangeDutyCycle(50)

    def stop(self):
        self.left_pwm.ChangeDutyCycle(0)
        self.right_pwm.ChangeDutyCycle(0)

    def destroy(self):
        self.left_pwm.stop()
        self.right_pwm.stop()
        GPIO.cleanup()


def main(args=None):
    rclpy.init(args=args)
    node = MotorController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
