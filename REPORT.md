# MRT ROS2 Assignment 2 Report

## Task 1

### rqt_graph screenshot
![rqt_graph](./media/rosgraph.png)

## Task 2
### 1.
`[teleop node (teleop_twist_keyboard)] --(topic: /cmd_vel, type: geometry_msgs/msg/Twist) --> [ros_gz_bridge] --(gz topic: /cmd_vel, type: gz.msgs.Twist) --> [ DiffDrive plugin ] --> wheels spin`\
The topic name should be the same in ros2 and gazebo to allow `ros_gz_bridge`, when launched by terminal, to be able to allow ros2 and gazebo to communicate, I believe. However, if using a launch file to launch `ros_gz_bridge`, the topic names can be different as it has two separate fields for ros topic and gz topic.
### 2.
It's the DiffDrive Plugin which moves the wheels, which was implemented when I was creating the URDF for the rover. It listens to the topic /cmd_vel, uses the `wheel_separation` and `wheel_radius` data and sets the speeds of the wheels accordingly. One mistake I made was that I made the wheels to be oriented in a mirrored way on either side, that made my rover spin when I pressed i and move forward when I pressed j, which should be the opposite. When I set the orientation of all 4 wheels to be the same, the rover worked as it should've. So DiffDrive, turns out, requires the wheels to be oriented the same way.
### 3.
![config.yaml](./media/config.yaml.png)
`ros_topic_name`: is the topic to bridge from ros' side
`gz_topic_name`: is the topic to bridge from gazebo's side. I let both of them have the same name to make it easier to launch `ros_gz_bridge` from the terminal
`ros_type_name`: the type of message with which `ros_gz_bridge` communicates with ros
`gz_type_name`: the type of message with which `ros_gz_bridge` communicates with gazebo
`direction`: the direction of communication.
### 4.
`robot_state_publisher` reads the urdf from `/robot_description` topic, reads the 3d orientations of the links from `joint_state_publisher`, and publishes them to tf2, rviz2 reads the `/tf` topic, which lets rviz2 display the model at correct position. Without it, RViz would not be able to display any model as nothing is being published at `/robot_description` and `/tf` topics.
### 5.
Gazebo and Ros2 use different clocks by default. Normally, they're synced but as simulation load increases, the Gazebo clock might start lagging a bit. So we set `use_sim_time` from the nodes to TRUE, which reads seconds data from `/clock` topic published by `ros_gz_bridge`, which reads data from `/clock` topic published by gazebo and syncs ROS clock according to Gazebo clock, thus keeping both programs at sync. If the clocks are not synced, some time based information would get inaccurate, I think odometry is one such type of data.

https://drive.google.com/file/d/1KZQlDQG2tmUOoBnFCJlLcOJIQXGChRPH/view?usp=sharing\
Link to the driving video


![rqtgraph2_task2](./media/rosgraph_task2.png)
We can also notice the direction of data. `/cmd_vel` publishes to `ros_gz_bridge`, same for `/clock` and `/odom`. But, the direction of data for input data from keys is `ROS_TO_GZ`, so `ros_gz_bridge` should also publish to `/cmd_vel`. I think this is not shown as there are two `/cmd_vel` topics, one for ROS and one for gazebo, and the one shown in rqtgraph2 is the one belonging to ROS, which logically is publishing to `ros_gz_bridge`

![topic_list](./media/rosgraph_task2.topic_list.png)
`/clock`, `/odom` and `/cmd_vel` exist on both sides, as these are the topics I bridged using `ros_gz_bridge`. I could've named them differently for ros and Gazebo, and there names would've been different in that case.

## Task 3

### C1
The issue was that the executor, after having started the `on_set_mode` callback, couldn't do anything else until the callback had ended. Thus, the incoming response from the `/set_mode` service couldn't be received by the executor, which in turn couldn't give it to the command `result = self.check_client.call(Trigger.Request())`. Using an async client fixes the issue as now the executor can run other tasks while the command `result = await self.check_client.call_async(Trigger.Request())` waits for the response. I also had to  use a different callback group for `/self_check` as otherwise it would be waiting for a response to be filled into result, being in another group gives it the liberty to run without having a command in the previous group finish.
![success](./media/success.png)

### C2
I just ran into one error initially, I set the mode from `IDLE` to `MANUAL`, which automatically turned to `SAFE` as no message was being published on `/cmd_vel`. After that, I tried switching the mode to `IDLE` but the program just crashed.\
![error](./media/error.png)\
The crash was just because I had neither initialised `battery_node` nor set any value on the `/battery` topic manually, this means no value had yet been assigned to the `battery` variable or I think it had not been initialised as nothing caused it to. It would only initialise either if I set it or as a part of the callback of the subscriber on `/battery`./
Another error I ran into was, if I set the Mode from Mode A to Mode B, the message would be `The mode has successfully been set to A`. That's because I used `self.mode` in the message first and I changed its value to `request.mode` after the message command. Either I could've used `request.mode` in `message` command or I could've changed the value before it.\
#### Table

| Operation | Did Mode Change? | Result | Terminal Screenshot |
| ---- | ---- | ---- | ---- |
| IDLE to MANUAL | Yes | Pass | ![1](./media/1.png) |
| MANUAL to IDLE | No | Pass | ![2](./media/2.png) |
| MANUAL to FLY | No! | Pass | ![3](.media/3.png) |
| stop publishing on /cmd_vel | Yes, to SAFE after 0.5s | Pass | ![4](./media/4.png) |
| In AUTONOMOUS, publish no /cmd_vel | No | Pass | ![5](./media/5.png)
| Set Battery to 8 in AUTONOMOUS | Yes, to SAFE | Pass | ![6](./media/6.png) |
| In SAFE, ask for IDLE at battery 12 | No | Pass | ![7](./media/7.png) |
| In SAFE, ask for IDLE at battery 50 | Yes | Pass | ![8](./media/8.png) |
| In SAFE, ask for MANUAL | No | Pass | ![9](./media/9.png) |

### C3
First, instead of 30 seconds I published the missing data every 5 seconds (I wasn't patient enough). I first used the method to add a fake packet loss of 10% as given in the assignment. Then, after realising that these nodes communicate not through the localhost network but through memory, I set an Environment variable which forces them to communicate over Network. Thus I got three types of result in each Reliability Policy type.\

#### RELIABLE
![RELIABLE](./media/RELIABLE.png)\
- The first 4 values are when there was no fake packet loss, as expected they're 0.\
- The next 5 values (103) are the ones with `sudo tc qdisc add dev lo root netem loss 10%`. This is interesting as values are missing, but they're consistent and not increasing with the counter. This means there was an initial packet loss which disappears. In the node's terminals, I noticed that the subscriber node initiates some time after the publisher node. Maybe there is some sort of communication, through the network, to start one node after the other?\
- Now, the last 5 values (100-147) are the ones with fake packet loss enabled and forcing the nodes to communicate through the network. I expected there to be an initial packet loss, and then no packet loss as the messages are repeatedly sent until they arrive. However, there is still a small packet loss, but that is much lesser than 10%, it's in fact around 1%. How do I know that?\
```
I ran another test in this scenario, and the exact average of numbers missing each 5 seconds was 6.83.

Frequency = 100 hz
The program checks the missing numbers every 5 seconds. If the packet loss was 10, every 5 seconds 10% messages would be lost, i.e. 10% of 5*100 messages = 50 messages. 
Here, 6.83 messages are lost every 5 seconds, thus the packet loss is nearly 1.37%. 
```
Maybe there is a packet loss even in the internal workings of RELIABLE Reliability Policy Type... 

#### BEST_EFFORT
![BEST_EFFORT](./media/BEST_EFFORT.png)
This is closer to what I was expecting.\
- The first few 0's are without any packet loss as expected\
- The next values, 136's, are the ones with packet loss of 10% but nodes communicating over memory. Similar to RELIABLE, there is a delay in the startup of publisher and subscriber, causing an initial mismatch in the readings but that stays constant.\
- The values from 323 to 528 are the ones with packet loss of 10% and nodes are also communicating over network. There is an initial delay which caused around 323 missing values, after which over each 5 seconds there is an average of 50 missing packets, as expected from BEST_EFFORT as it just sends the data once without caring about whether it reached or not.\
(Also, I ran multiple test in BEST_EFFORTS 3rd scenario, and the _initial delay_ ranged from 60 to 300, taking values around 130, 220, 270, in multiple tests.)

#### Table  
##### What I expect
| QoS | Messages sent | Messages missing |
| ---- | ---- | ---- |
| RELIABLE | 3000 | 3000 |
| BEST_EFFORT | 3000 | 2700 |

##### What I got
| QoS | Messages sent | Messages missing |
| ---- | ---- | ---- |
| RELIABLE | 2838 | 2700 |
| BEST_EFFORT | 2844 | 2388 |\

Seeing that the messages sent is less than 3000 is understandable, as the python nodes would need some time to start up. And in case of BEST_EFFORT, the result makes sense, the number of messages received is almost 300 less than the number of messages received + an initial delay. 
But in case of RELIABLE, it seems like there is that initial delay, and if there is a packet loss (as seen in the previous tests), it is not a lot. But I still can't exactly understand why there is a packet loss in case of RELIABLE too. This

The last case, `BEST_EFFORT` publisher and `RELIABLE` subscriber, does not permit the communication of any messages between them. This error was being shown upon starting the launch file, ![incompatible](./media/incompatible.png). In ROS2 documentation, this combination is listed as invalid. ![invalid](./media/compatibility.png).

### C4

Initially I was launching all the nodes individually and could find only one bug, this message was being displayed when launching `/health_monitor`. `New publisher discovered on topic 'battery', offering incompatible QoS. No messages will be received from it. Last incompatible policy: RELIABILITY`. This is the same error that was displayed in the previous challenge, when using `BEST_EFFORT` publisher and `RELIABLE` subscriber. In `rqt_graph`, by hovering over the arrows from publisher to topic and topic to subscriber, I could see the QoS settings, publisher `/battery_sensor` was set to `BEST_EFFORT` and subscriber `/health_monitor` was set to `RELIABLE`. This is an incompatible publisher-subscriber QoS setting as seen previously. Thus, I changed the subscriber to use `BEST_EFFORT` in Reliability Policy instead and that fixed this issue. Because I was launching the nodes individually, everything was working perfectly and I couldn't find the other two bugs.\
When I realised after a long time that there is a launch file too, I launched it (Duh!). Upon launching, I echoed the topic `/battery` first and then tried echoing `/health_status`, which didn't display anything. Then I echoed `/cmd_vel_raw` which displayed the values as intended however there was no topic named `/cmd_vel`. I saw the topic list and found there is a topic named `/rover/cmd_vel` and a node named `/rover/speed_limiter`. It seemed like the word `/rover` was being added before the node and its associated topics. This seems like a namespace as described in the `creating a launch file` tutorial. I checked the launch file, and removed the `rover` namespace from the launch parameters of `/speed_limiter` node. I couldn't predict the cause of nothing being shown on `/battery` topic, but there was an odd `/use_sim_time` set to `true` in the parameters of `/health_monitor`. This parameter I used to sync the times of ros and gazebo, as it would read the seconds from `/clock` topic. I echoed `/clock` topic, it displayed nothing! And there was no need to set this parameter to true, so I set it to false and `/health_monitor` too now worked as it should and `/health_status` displayed correct statuses.

### C5

At each tick (0.1 seconds), the rover calculates the heading error. If its absolute value is larger than 0.5, it stops if moving and turns till the error becomes less than 0.1. But, when the error gets less than 0.5, the rover starts to move forward while also turning. When the error is less than 0.1, the rover only moves in the forward direction.\
The reason I decided to make the rover move for a smaller heading error is that without it, when the rover got closer to the target, it stopped a lot which was because it's really easy to overshoot the heading error if the rover is nearer to the target.\
When the rover would be behind the target, it would at times turn the longer angle rather than the short angle. I capped the angles between -pi and pi using math.atan2 function to fix that.

https://drive.google.com/file/d/17dHlJzm0C8s4BIIKE0zC3miGDcuoOrxa/view?usp=sharing\
The link to the video.\
The rover behaves a bit weirdly at the first point, I'm still trying to figure out why it stops in between and continues again, only for the first point.
