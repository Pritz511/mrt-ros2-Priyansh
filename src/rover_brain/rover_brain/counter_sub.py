import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from std_msgs.msg import Int32, String

class CounterSubscriber(Node):
    def __init__(self):
        super().__init__('counter_sub')
        qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.count_sub = self.create_subscription(Int32, 'count_topic', self.sub_callback, qos)
        self.pub_missing = self.create_publisher(String, 'missing_topic', 10)
        self.timer = self.create_timer(30, self.timer_callback)
        self.counter = 1
        self.missing_numbers = 0
    
    def sub_callback(self, msg):
        self.received_counter = msg.data
        self.missing_numbers = self.received_counter - self.counter
        self.get_logger().info(f'Received {self.received_counter}, current {self.counter}')        
        self.counter += 1
        
    def timer_callback(self):
        self.total_missing = String()
        self.total_missing.data = f'Number of numbers missing = {self.missing_numbers}'
        self.pub_missing.publish(self.total_missing)

def main():
    rclpy.init()
    rclpy.spin(CounterSubscriber())
