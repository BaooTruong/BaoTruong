# F1TENTH Reactive Controller Competition

## 1. Author Information

| Information    | Details                                    |
| -------------- | ------------------------------------------ |
| Full Name      | Truong Pham Gia Bao                        |
| University     | Tongmyong University                       |
| Country        | South Korea                                |
| Course         | Autonomous Vehicles                        |
| Project        | Reactive Controller Competition in F1TENTH |
| Assigned Track | São Paulo                                  |

## 2. Project Overview

This project focuses on developing an autonomous racing system using F1TENTH Gym and ROS 2 Humble.

The main objective is to implement a reactive Follow-the-Gap controller for autonomous navigation and obstacle avoidance.

The project also includes multi-vehicle racing, static and dynamic obstacle challenges, lap counting, lap-time monitoring, and ROS bag recording.

## 3. Development Environment

- **Operating System:** Ubuntu 22.04
- **ROS:** ROS 2 Humble
- **Simulator:** F1TENTH Gym
- **Visualization:** RViz2
- **Programming:** Python and C++
- **Racing Track:** São Paulo

## 4. Main Features

- **Reactive Controller:** Follow-the-Gap algorithm for autonomous driving.
- **LiDAR Obstacle Avoidance:** Detecting obstacles and selecting safe driving directions.
- **Static Obstacle Challenge:** Navigating around five static obstacles.
- **Dynamic Obstacle Challenge:** Multi-vehicle racing and overtaking.
- **Multi-Vehicle Simulation:** One Ego vehicle and three opponent vehicles.
- **Lap Counter:** Automatically monitoring completed laps.
- **Lap Time Monitoring:** Recording lap-time information.
- **ROS Bag Recording:** Recording and replaying simulation data.
- **Visualization:** Real-time simulation using RViz2.

## 5. Project Structure

| Directory              | Description                                     |
| ---------------------- | ----------------------------------------------- |
| `src/controllers/`     | Autonomous driving controllers and race monitor |
| `src/f1tenth_gym_ros/` | Simulation package and maps                     |
| `src/path_planning/`   | Path planning tools                             |
| `src/waypoints/`       | Waypoint data                                   |
| `Laboratories/`        | Seven laboratory reports                        |
| `videos/`              | Demonstration videos                            |
| `img/`                 | Project images                                  |
| `runsim`               | Simulation startup script                       |

## 6. How to Launch the Complete System

**Step 1 – Launch the Simulator**

Open Terminal 1:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch f1tenth_gym_ros gym_bridge_launch.py
```

**Step 2 – Start Car 1**

Open Terminal 2:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan \
-p drive_topic:=/opp_drive
```

**Step 3 – Start Car 2**

Open Terminal 3:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan_2 \
-p drive_topic:=/opp_drive_2
```

**Step 4 – Start Car 3**

Open Terminal 4:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan_3 \
-p drive_topic:=/opp_drive_3
```

**Step 5 – Start Car 4**

Open Terminal 5:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers gap_node
```

**Step 6 – Start Race Monitor**

Open Terminal 6:

```
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers race_monitor
```

### Race Monitoring Results

**1. Race Monitor Summary**

![Race Monitor Summary](img/race_monitor_summary.png)

**2. Lap Counter Output**

![Lap Counter Output](img/lap_counts_output.png)

**3. Lap Time Output**

![Lap Time Output](img/lap_times_output.png)

**4. Lap Counter – Single Message**

![Lap Counter Single Message](img/lap_counts_once.png)

## 7. Lap Counter and Lap Time Monitoring

Check completed laps:

```
ros2 topic echo /competition/lap_counts
```

Check lap times:

```
ros2 topic echo /competition/lap_times
```

Get the latest lap-count message once:

```
ros2 topic echo /competition/lap_counts --once
```

## 8. Laboratory Reports

The project includes seven laboratory exercises:

Lab 1 | Lab 2 | Lab 3 | Lab 4 | Lab 5 | Lab 6 | Lab 7

## 9. Demonstration Videos

**Main Project Demonstration**

[Watch Main Project Video](https://www.youtube.com/watch?v=Zsa4oP5Zw2A)

**Lap Counter and Lap Time Update**

[Watch Lap Monitoring Update](https://www.youtube.com/watch?v=cHzKhxgB9Jk)

## 10. Conclusion

This project demonstrates the implementation of a reactive Follow-the-Gap controller using ROS 2 and the F1TENTH simulation environment.

It combines autonomous driving, LiDAR-based obstacle avoidance, multi-vehicle racing, lap counting, and lap-time monitoring.

The project provides practical experience in autonomous vehicle development and reactive racing algorithms.

---

**Author:** Truong Pham Gia Bao  
**University:** Tongmyong University  
**Project:** F1TENTH Reactive Controller Competition
