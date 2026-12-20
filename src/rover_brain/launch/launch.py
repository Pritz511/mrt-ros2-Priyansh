from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package = 'rover_brain',
            executable = 'counter_sub',
            output = 'screen',
        ),
        Node(
            package = 'rover_brain',
            executable = 'counter_pub',
            output = 'screen'
        )
    ])
