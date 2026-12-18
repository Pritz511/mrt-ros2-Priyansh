import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    urdf_path=os.path.join(get_package_share_directory('rover_description'),'urdf','rover.urdf')
    return LaunchDescription([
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
        )
    ])
