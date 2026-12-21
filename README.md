# MRT ROS2 Assignment 2

## Task 1
### build
In the desired folder, run these commands
```
git clone https://github.com/Pritz511/mrt-ros2-Priyansh.git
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


## Task 2
Having sourced into the terminal, run `ros2 launch rover_gazebo launch.py` to launch the simulator and ros_gz_bridge.\
Then run `ros2 run teleop_twist_keyboard teleop_twist_keyboard` to run the node which allows you to control the rover through keyboard.

## Task 3

### C1
Source into the terminal\
To run the two nodes, use `ros2 run rover_brain health_node` and `ros2 run rover_brain mode_server`\

### C2
Source\
Run `ros2 run rover_basics mode_server` to run the mode_server.

### C3
Source into the terminal\
Run `ros2 launch rover_brain launch.py` to run both `counter_sub` and `counter_pub`.
To change the QoS Setting, modify line 9 accordingly in both `counter_sub.py` and `counter_pub.py` in `/src/rover_brain/rover_brain`.
To add packet loss, run `sudo tc qdisc add dev lo root netem loss 10%` in a terminal and `export FASTDDS_BUILTIN_TRANSPORTS=UDPv4` in the terminal before launching the launch file.\
To remove packet loss, run `sudo tc qdisc del dev lo root` and `unset FASTDDS_BUILTIN_TRANSPORTS` similarly.

### C4
Source\
Run `ros2 launch rover_power_guard bringup.launch.py`

### C5
Source\
Run `ros2 launch rover_gazebo launch.py` and `ros2 run rover_gazebo waypoint_driver`.
