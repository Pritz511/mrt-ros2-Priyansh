#MRT ROS2 Assignment 2

##Task 1
###build
In the cloned folder, run these commands
'''
colcon build --symlink-install
source install/setup.bash
'''

###to run
Open the terminals for each command listed below and make sure to source in each one beforehand.
'''
- ros2 launch rover_basics bringup.launch.py
- ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: 'AUTO'}" #In my node, the rover starts at MANUAL mode
- ros2 topic echo /battery
- ros2 topc echo /mode
- 'rqt_graph' or 'ros2 run rqt_graph rqt_graph'

###rqt_graph screenshot
![rqt_graph]{./media/rosgraph.png}
