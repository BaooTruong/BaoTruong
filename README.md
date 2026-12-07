# F1TENTH Autonomous Racing Simulation

## 1. Author Information

| Information | Details |
|---|---|
| Full Name | Trương Phạm Gia Bảo |
| University | Tongmyong University |
| Country | South Korea |
| Project | F1TENTH Autonomous Racing Simulation |
| Role | Project Developer |

## 2. Project Overview

This project develops an autonomous racing simulation using F1TENTH Gym and ROS 2 Humble.

It includes seven laboratory exercises and additional development of autonomous driving, multi-vehicle racing, path planning, and race monitoring.

## 3. Development Environment

- **Operating System:** Ubuntu 22.04
- **ROS:** ROS 2 Humble
- **Simulator:** F1TENTH Gym
- **Visualization:** RViz2
- **Programming:** Python and C++

## 4. Main Features

- **Autonomous Driving:** Gap Following, Pure Pursuit, PID, MPC, RRT, and TTC.
- **LiDAR Obstacle Avoidance:** Detecting and avoiding obstacles.
- **Path Planning:** Waypoint recording and path following.
- **Multi-Vehicle Racing:** Four vehicles in one simulation.
- **Race Track:** São Paulo map and other available maps.
- **Lap Counter:** Monitoring completed laps.
- **Lap Time Monitoring:** Tracking lap-time information.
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

This project demonstrates practical applications of ROS 2, autonomous vehicle control, LiDAR-based obstacle avoidance, path planning, multi-vehicle simulation, and race monitoring.

---

**Author:** Trương Phạm Gia Bảo  
**University:** Tongmyong University  
**Project:** F1TENTH Autonomous Racing Simulation
