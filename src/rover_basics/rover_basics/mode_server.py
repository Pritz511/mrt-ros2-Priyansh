import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
from rover_interfaces.srv import SetMode
from geometry_msgs.msg import Twist

class ModeService(Node):
    def __init__(self):
        super().__init__('mode_server')
        self.service = self.create_service(SetMode, '/set_mode', self.mode_service_callback)
        self.pub = self.create_publisher(String, '/mode', 10)  
        self.timer_vel = self.create_timer(0.1, self.timer_vel_callback)
        self.timer = self.create_timer(1, self.timer_callback)
        self.battery_sub = self.create_subscription(Float32, '/battery', self. battery_sub_callback, 10)
        self.autochecker = self.create_subscription(Twist, '/cmd_vel', self.autochecker_callback, 10)
        self.mode = "IDLE"
        self.twist_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.i = 0
            
    def battery_sub_callback(self, msg):
        self.battery = msg.data
        if self.battery < 10.0:
            self.mode = "SAFE"

    def mode_service_callback(self, request, response):
        allowed_modes = {
            "IDLE": {"MANUAL", "AUTONOMOUS", "SAFE"},
            "MANUAL": {"AUTONOMOUS", "SAFE"},
            "AUTONOMOUS": {"MANUAL", "SAFE"},
            "SAFE": {"SAFE"}
        }
        if request.mode in allowed_modes[self.mode]:
            response.success = True
            self.mode = request.mode
            response.message = f"The mode has successfully been set to {self.mode}"
            return response
        elif request.mode == "IDLE" and self.mode == "SAFE" and self.battery > 15.0:
                response.success = True
                self.mode = request.mode
                response.message = f"The mode has successfully been set to {self.mode}"
                return response                
        elif request.mode == "FLY":
            response.success = False
            response.message = f"Rovers can't Fly! Current Mode is {self.mode}"
            return response
        else:
            response.success = False
            response.message = f"Operation not permitted. Current Mode is {self.mode}"
            return response
    def autochecker_callback(self, vel_msg):
            self.i = 0

    def timer_callback(self):
        current_mode = String()
        current_mode.data = self.mode
        self.pub.publish(current_mode)
        self.get_logger().info(f"Publishing mode {self.mode}")
        
    def timer_vel_callback(self):
        self.i += 1
        if self.i > 5 and self.mode == "MANUAL":
            self.mode = "SAFE"
            self.twist_pub.publish(Twist())
        
def main(args=None):
    rclpy.init(args=args)
    
    mode_service = ModeService()
    
    rclpy.spin(mode_service)
    
    mode_service.destroy_node()
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
