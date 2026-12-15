import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rover_interfaces.srv import SetMode

class ModeService(Node):
    def __init__(self):
        super().__init__('mode_server')
        self.service = self.create_service(SetMode, '/set_mode', self.mode_service_callback)
        self.pub = self.create_publisher(String, '/mode', 10)  
        timer_period = 1
        self.timer = self.create_timer(timer_period, self.timer_callback)        
        self.mode = "MANUAL"
            
    def mode_service_callback(self, request, response):
        self.mode = request.mode
        response.success = True
        response.message = f"The mode has successfully been set to {self.mode}"
        return response
            
    def timer_callback(self):
        current_mode = String()
        current_mode.data = self.mode
        self.pub.publish(current_mode)
        self.get_logger().info(f"Publishing mode {self.mode}")
        
def main(args=None):
    rclpy.init(args=args)
    
    mode_service = ModeService()
    
    rclpy.spin(mode_service)
    
    mode_service.destroy_node()
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
