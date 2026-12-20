import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from std_msgs.msg import Int32

class CounterPublisher(Node):
    def __init__(self):
        super().__init__('counter_pub')
        qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.count_pub = self.create_publisher(Int32, 'count_topic', qos)
        self.i = 1
        self.timer = self.create_timer(0.01, self.timer_callback)
        
    def timer_callback(self):
        msg = Int32()
        msg.data = self.i
        self.count_pub.publish(msg)
        self.get_logger().info(f'Published {self.i}')
        self.i += 1
        
def main():
    rclpy.init()
    rclpy.spin(CounterPublisher())
