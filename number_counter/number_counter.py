import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64


class NumberCounterNode(Node):

    def __init__(self):
        super().__init__("number_counter")

        self.counter_ = 0

        self.subscriber_ = self.create_subscription(
            Int64,
            "/number",
            self.callback_number,
            10
        )

        self.publisher_ = self.create_publisher(
            Int64,
            "/number_count",
            10
        )

    def callback_number(self, msg):
        self.counter_ += msg.data

        self.get_logger().info(str(self.counter_))

        new_msg = Int64()
        new_msg.data = self.counter_

        self.publisher_.publish(new_msg)


def main(args=None):
    rclpy.init(args=args)

    node = NumberCounterNode()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == "__main__":
    main()