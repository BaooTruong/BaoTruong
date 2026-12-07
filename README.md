# F1TENTH Reactive Controller Competition

## 1. Author Information

| Information | Details |
|---|---|
| Full Name | Truong Pham Gia Bao |
| University | Tongmyong University |
| Country | South Korea |
| Course | Autonomous Vehicles |
| Project | Reactive Controller Competition in F1TENTH |
| Assigned Track | São Paulo |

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

| Directory | Description |
|---|---|
| `src/controllers/` | Autonomous driving controllers and race monitor |
| `src/f1tenth_gym_ros/` | Simulation package and maps |
| `src/path_planning/` | Path planning tools |
| `src/waypoints/` | Waypoint data |
| `Laboratories/` | Seven laboratory reports |
| `videos/` | Demonstration videos |
| `img/` | Project images |
| `runsim` | Simulation startup script |

## 6. How to Launch the Complete System

**Step 1 – Launch the Simulator**

Open Terminal 1:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch f1tenth_gym_ros gym_bridge_launch.py
```

**Step 2 – Start Car 1**

Open Terminal 2:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan \
-p drive_topic:=/opp_drive
```

**Step 3 – Start Car 2**

Open Terminal 3:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan_2 \
-p drive_topic:=/opp_drive_2
```

**Step 4 – Start Car 3**

Open Terminal 4:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers opponent_node --ros-args \
-p scan_topic:=/opp_scan_3 \
-p drive_topic:=/opp_drive_3
```

**Step 5 – Start Car 4**

Open Terminal 5:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers gap_node
```

**Step 6 – Start Race Monitor**

Open Terminal 6:

```bash
cd ~/F1Tenth-Repository
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run controllers race_monitor
```

### Race Monitoring Results

**1. Race Monitor – Screenshot 1**

![Race Monitor 1](img/race_monitor_1.png)

**2. Race Monitor – Screenshot 2**

![Race Monitor 2](img/race_monitor_2.png)

**3. Lap Counter Output**

![Lap Counter](img/lap_counts_output.png)

**4. Lap Time Output**

![Lap Time](img/lap_times_output.png)

**5. Race Monitor Summary**

![Race Monitor Summary](img/race_monitor_summary.png)

## 7. Lap Counter and Lap Time Monitoring

Check completed laps:

```bash
ros2 topic echo /competition/lap_counts
```

Check lap times:

```bash
ros2 topic echo /competition/lap_times
```

Get the latest lap-count message once:

```bash
ros2 topic echo /competition/lap_counts --once
```

## 8. Laboratory Reports

The project includes seven laboratory exercises:

[Lab 1](Laboratories/Lab_1.md) | [Lab 2](Laboratories/Lab_2.md) | [Lab 3](Laboratories/Lab_3.md) | [Lab 4](Laboratories/Lab_4.md) | [Lab 5](Laboratories/Lab_5.md) | [Lab 6](Laboratories/Lab_6.md) | [Lab 7](Laboratories/Lab_7.md)

## 9. Demonstration Videos

**Main Project Demonstration**

[![Main Project Demo](https://img.youtube.com/vi/Zsa4oP5Zw2A/hqdefault.jpg)](https://www.youtube.com/watch?v=Zsa4oP5Zw2A)

[Watch Main Project Video](https://www.youtube.com/watch?v=Zsa4oP5Zw2A)

**Lap Counter and Lap Time Update**

[![Lap Monitoring Update](https://img.youtube.com/vi/cHzKhxgB9Jk/hqdefault.jpg)](https://www.youtube.com/watch?v=cHzKhxgB9Jk)

[Watch Lap Monitoring Update](https://www.youtube.com/watch?v=cHzKhxgB9Jk)

## 10. Conclusion

This project demonstrates the implementation of a reactive Follow-the-Gap controller using ROS 2 and the F1TENTH simulation environment.

It combines autonomous driving, LiDAR-based obstacle avoidance, multi-vehicle racing, lap counting, and lap-time monitoring.

The project provides practical experience in autonomous vehicle development and reactive racing algorithms.

---

**Author:** Truong Pham Gia Bao  
**University:** Tongmyong University  
**Project:** F1TENTH Reactive Controller Competition
