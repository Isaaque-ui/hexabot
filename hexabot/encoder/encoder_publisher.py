import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, Float32
import RPi.GPIO as GPIO
import time

# Encoder pins (adjust if needed)
LEFT_ENC_A = 5
LEFT_ENC_B = 6
RIGHT_ENC_A = 13
RIGHT_ENC_B = 19

# Encoder constants
WHEEL_RADIUS = 0.032   # meters
PPR = 1024             # pulses per revolution
GEAR_RATIO = 1


class EncoderPublisher(Node):
    def __init__(self):
        super().__init__('encoder_publisher')

        # Publishers
        self.left_ticks_pub = self.create_publisher(Int32, 'encoder_left', 10)
        self.right_ticks_pub = self.create_publisher(Int32, 'encoder_right', 10)
        self.left_speed_pub = self.create_publisher(Float32, 'speed_left', 10)
        self.right_speed_pub = self.create_publisher(Float32, 'speed_right', 10)

        # GPIO setup
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(LEFT_ENC_A, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(LEFT_ENC_B, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(RIGHT_ENC_A, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(RIGHT_ENC_B, GPIO.IN, pull_up_down=GPIO.PUD_UP)

        # Tick counters
        self.left_ticks = 0
        self.right_ticks = 0

        # Last update time
        self.last_time = time.time()

        # Callbacks
        GPIO.add_event_detect(LEFT_ENC_A, GPIO.BOTH, callback=self.left_callback)
        GPIO.add_event_detect(RIGHT_ENC_A, GPIO.BOTH, callback=self.right_callback)

        # Timer for publishing
        self.timer = self.create_timer(0.1, self.publish_data)

    def left_callback(self, channel):
        a = GPIO.input(LEFT_ENC_A)
        b = GPIO.input(LEFT_ENC_B)
        if a == b:
            self.left_ticks += 1
        else:
            self.left_ticks -= 1

    def right_callback(self, channel):
        a = GPIO.input(RIGHT_ENC_A)
        b = GPIO.input(RIGHT_ENC_B)
        if a == b:
            self.right_ticks += 1
        else:
            self.right_ticks -= 1

    def publish_data(self):
        now = time.time()
        dt = now - self.last_time
        self.last_time = now

        # Publish ticks
        self.left_ticks_pub.publish(Int32(data=self.left_ticks))
        self.right_ticks_pub.publish(Int32(data=self.right_ticks))

        # Calculate speed (m/s)
        ticks_per_rev = PPR * GEAR_RATIO
        left_speed = (2 * 3.1416 * WHEEL_RADIUS * (self.left_ticks / ticks_per_rev)) / dt
        right_speed = (2 * 3.1416 * WHEEL_RADIUS * (self.right_ticks / ticks_per_rev)) / dt

        self.left_speed_pub.publish(Float32(data=left_speed))
        self.right_speed_pub.publish(Float32(data=right_speed))

        # Reset ticks after each publish
        self.left_ticks = 0
        self.right_ticks = 0

    def destroy(self):
        GPIO.cleanup()


def main(args=None):
    rclpy.init(args=args)
    node = EncoderPublisher()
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
