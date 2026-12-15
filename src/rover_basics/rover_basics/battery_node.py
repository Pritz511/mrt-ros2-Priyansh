import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Battery(Node):

    def __init__(self):
        super().__init__('battery_node')
        self.battery_pub = self.create_publisher(Float32, '/battery', 10)
        self.declare_parameter('drain_rate', 1.0)
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.callback)
        self.battery = 100.0
        self.i = 0

    def callback(self):
        self.get_logger().info(f"The current Battery level is {self.battery}")
        drain_rate_var = self.get_parameter('drain_rate').get_parameter_value().double_value
        msg = Float32()
        msg.data = self.battery
        self.battery_pub.publish(msg)
        self.i += 1
        math_drain_rate = 20/drain_rate_var
        if self.i >= math_drain_rate:
            self.battery -= 1
            self.i = 0
            
def main(args=None):
    rclpy.init(args=args)
    
    battery_node = Battery()
    
    rclpy.spin(battery_node)
    
    battery_node.destroy_node()
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()
