# MRT ROS2 Assignment 2

## Task 1
### build
In the cloned folder, run these commands
```
colcon build --symlink-install
source install/setup.bash
```

### to run
Open the terminals for each command listed below and make sure to source in each one beforehand.

#### launch
`ros2 launch rover_basics bringup.launch.py`

#### call service or edit parameter
```
ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: 'AUTO'}"
ros2 param set /battery_node drain_rate 5.0 
```
(In my node, the rover starts at MANUAL mode)\
(Use a float value for drain_rate, for example 5.0)


#### echo topics
```
ros2 topic echo /battery
ros2 topic echo /mode
```

#### See the rqt_graph
`rqt_graph`\
OR\
`ros2 run rqt_graph rqt_graph`


### rqt_graph screenshot
![rqt_graph](./media/rosgraph.png)
