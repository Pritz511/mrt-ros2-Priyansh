from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    return LaunchDescription([
        Node(
            package = 'rover_basics',
            namespace = '',
            executable = 'battery_node',
            output='screen',
        ),
        Node(
            package = 'rover_basics',
            namespace = '',
            executable = 'mode_server',
            output='screen',
        )
    ])
