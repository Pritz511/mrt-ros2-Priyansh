import math
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Pose2D, Twist

class WaypointDriver(Node):
    def __init__(self):
        super().__init__('waypoint_driver')
        self.pose_pub = self.create_publisher(Pose2D, '/pose', 10)
        self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self.x_des = 2
        self.y_des = 0
        timer = self.create_timer(0.1, self.timer_callback)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.x = None
        self.y = None
        self.yaw = None
        
    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.q = msg.pose.pose.orientation
        self.yaw = math.atan2(2*(self.q.w*self.q.z + self.q.x*self.q.y), 1 - 2*(self.q.y*self.q.y + self.q.z*self.q.z))
        
        pose = Pose2D()
        pose.x = self.x
        pose.y = self.y
        pose.theta = self.yaw
        self.pose_pub.publish(pose)
        
    def timer_callback(self):
        cmd = Twist()
        if self.x is None:
            return
        if self.y is None:
            return
        if self.q is None:
            return
        desired_angle = math.atan2(self.y_des-self.y, self.x_des-self.x)
        turn_angle = desired_angle - self.yaw
        turn_angle = math.atan2(math.sin(turn_angle), math.cos(turn_angle))
        dist = math.sqrt((self.x_des - self.x)**2 + (self.y_des - self.y)**2)
        if -0.5 <= turn_angle <= -0.1 or 0.1 <= turn_angle <= 0.5:
            cmd.angular.z = turn_angle*0.4
            cmd.linear.x = dist
        elif turn_angle >= 0.5 or turn_angle <= -0.5:
            cmd.angular.z = turn_angle*0.4
        else:
            cmd.angular.z = 0.0
            if dist >= 0.2:
                cmd.linear.x = dist
            else:
                cmd.linear.x = 0.0
        if dist < 0.2 and self.x_des == 2 and self.y_des == 0:
            self.x_des = 2
            self.y_des = 2
            dist = math.sqrt((self.x_des - self.x)**2 + (self.y_des - self.y)**2)
        if dist < 0.2 and self.x_des == 2 and self.y_des == 2:
            self.x_des = 0
            self.y_des = 2
            dist = math.sqrt((self.x_des - self.x)**2 + (self.y_des - self.y)**2)
        if dist < 0.2 and self.x_des == 0 and self.y_des == 2:
            self.x_des = 0
            self.y_des = 0
            dist = math.sqrt((self.x_des - self.x)**2 + (self.y_des - self.y)**2)
        if dist < 0.2 and self.x_des == 0 and self.y_des == 0:
            self.x_des = 2
            self.y_des = 0
            dist = math.sqrt((self.x_des - self.x)**2 + (self.y_des - self.y)**2)
        cmd.linear.x = max(-0.5, min(0.5, cmd.linear.x))
        cmd.angular.z = max(-1.0, min(1.0, cmd.angular.z))
        self.cmd_pub.publish(cmd)
        
def main():
    rclpy.init()
    rclpy.spin(WaypointDriver())
