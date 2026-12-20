import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution, LaunchConfiguration, TextSubstitution
from launch_ros.substitutions import FindPackageShare
from ros_gz_bridge.actions import RosGzBridge
def generate_launch_description():
    declare_bridge_name_cmd = DeclareLaunchArgument(
        'bridge_name', default_value='ros_gz_bridge'
    )
    declare_config_file_cmd = DeclareLaunchArgument(
        'config_file', default_value=PathJoinSubstitution([FindPackageShare('rover_gazebo'),'config','config.yaml'])
    )
    urdf_path=os.path.join(get_package_share_directory('rover_description'),'urdf','rover.urdf')
    return LaunchDescription([
        declare_bridge_name_cmd,
        declare_config_file_cmd,
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])
            ]),
            launch_arguments={
                'gz_args':'-r empty.sdf'
            }.items()
        ),
        Node(
            package='ros_gz_sim',
            executable='create',
            output='screen',
            arguments=['-name', 'my_rover', '-file', urdf_path, '-z', '2.1',],
        ),
        RosGzBridge(
            bridge_name=LaunchConfiguration('bridge_name'),
            config_file=LaunchConfiguration('config_file'),
        ),
    ])
