# F1TENTH Autonomous Racing Simulation
## Final Project Report

**Course Project — Tongmyong University**

**Author:** Trương Phạm Gia Bảo  
**Platform:** Ubuntu 22.04 LTS  
**Middleware:** ROS 2 Humble  
**Simulation:** F1TENTH Gym  
**Visualization:** RViz2  
**Programming Languages:** Python, C++

---

# 1. Project Overview

This project focuses on developing and experimenting with an autonomous racing system using the F1TENTH simulation environment.

The project uses ROS 2 Humble and F1TENTH Gym to study autonomous vehicle control, LiDAR-based obstacle detection, path planning, multi-vehicle simulation, and race monitoring.

The work was completed through a series of laboratory exercises (Lab 1–Lab 7), followed by the integration and development of additional features for the final simulation.

The final project includes:

- F1TENTH simulation environment setup.
- ROS 2 package configuration and development.
- Multiple autonomous driving controllers.
- LiDAR-based reactive driving.
- Path planning and waypoint recording.
- Multi-vehicle simulation.
- São Paulo circuit map integration.
- Lap counter monitoring.
- Simulation visualization using RViz2.
- Video demonstrations and project documentation.

## Project Objectives

1. Understand the F1TENTH autonomous racing platform.
2. Learn how to develop ROS 2 nodes for autonomous vehicles.
3. Implement and experiment with different driving controllers.
4. Understand LiDAR-based obstacle avoidance.
5. Integrate multiple vehicles into one simulation.
6. Monitor vehicle progress and lap counts.
7. Build a complete and reproducible simulation workflow.

---

# 2. Development Environment

The project was developed using the following environment:

| Component | Configuration |
|---|---|
| Operating System | Ubuntu 22.04 LTS |
| ROS Distribution | ROS 2 Humble |
| Simulation Framework | F1TENTH Gym |
| Visualization | RViz2 |
| Programming Language | Python |
| Additional Language | C++ |
| Build System | Colcon |
| Robot Communication | ROS 2 Topics |
| Map Format | PNG and YAML |

**Note:** The project was developed and tested in the local Ubuntu environment. A completely clean installation on another computer has not yet been independently verified.

---

# 3. Project Development Process

The project was developed in several stages.

## Stage 1 — Environment Installation

The first stage involved preparing the Ubuntu development environment and installing the necessary ROS 2 and F1TENTH dependencies.

Main tasks:

- Install Ubuntu 22.04.
- Install ROS 2 Humble.
- Configure the ROS 2 environment.
- Install required dependencies.
- Download and configure the F1TENTH repository.
- Build the ROS 2 workspace.
- Launch the simulator and verify the environment.

The installation process and initial setup are documented in the demonstration videos.

**Demonstration:**
- [Install Dependencies](videos/Install_Dependencies.mp4)
- [Install F1TENTH](videos/Install_F1TENTH.mp4)

## Stage 2 — Laboratory Exercises (Lab 1–Lab 7)

Seven laboratory exercises were completed during the development process.

Each laboratory helped build the knowledge and practical skills required for the final autonomous racing project.

| Laboratory | Documentation |
|---|---|
| Lab 1 | [Lab 1 Report](Laboratories/Lab_1.md) |
| Lab 2 | [Lab 2 Report](Laboratories/Lab_2.md) |
| Lab 3 | [Lab 3 Report](Laboratories/Lab_3.md) |
| Lab 4 | [Lab 4 Report](Laboratories/Lab_4.md) |
| Lab 5 | [Lab 5 Report](Laboratories/Lab_5.md) |
| Lab 6 | [Lab 6 Report](Laboratories/Lab_6.md) |
| Lab 7 | [Lab 7 Report](Laboratories/Lab_7.md) |

The laboratory reports include the implementation process, code, experiments, and relevant figures.

---

# 4. System Architecture

The project is organized into several ROS 2 packages and supporting resources.

## Main Components

### 4.1 F1TENTH Gym ROS 2 Package

Location:

`src/f1tenth_gym_ros/`

This package provides the connection between the F1TENTH Gym simulator and ROS 2.

Main responsibilities:

- Launch the simulation.
- Connect the simulator to ROS 2.
- Publish vehicle sensor information.
- Receive vehicle driving commands.
- Load maps and simulation configurations.
- Provide robot models and RViz2 visualization resources.

### 4.2 Controllers Package

Location:

`src/controllers/`

This package contains the driving controllers developed and used throughout the project.

Available controller implementations include:

| Controller | Main Purpose |
|---|---|
| Gap Following | Reactive obstacle avoidance using LiDAR |
| Pure Pursuit | Path-following control |
| PID | Feedback control |
| MPC | Model Predictive Control |
| RRT | Sampling-based path planning |
| TTC | Time-to-Collision-based driving logic |
| Opponent Controller | Autonomous behavior for opponent vehicles |
| Race Monitor | Lap counting and race progress monitoring |

These implementations provide a basis for comparing different autonomous driving approaches.

### 4.3 Path Planning Package

Location:

`src/path_planning/`

This package contains waypoint-related functionality.

Main file:

`waypoint_recorder.py`

It supports recording waypoint information for path planning and vehicle navigation experiments.

### 4.4 Waypoint Data

Location:

`src/waypoints/`

The repository includes:

`levine_path.csv`

This file stores waypoint data used in path-related experiments.

---

# 5. Simulation Environment

## 5.1 Available Maps

The simulator includes several map configurations.

| Map | Files |
|---|---|
| São Paulo | `SaoPaulo_map.png`, `SaoPaulo_map.yaml` |
| Spielberg | `Spielberg_map.png`, `Spielberg_map.yaml` |
| Spielberg Obstacles | `Spielberg_obs_map.png`, `Spielberg_obs_map.yaml` |
| Levine | `levine.png`, `levine.yaml` |
| Levine B | `levineB.png`, `levineB.yaml` |

The São Paulo map is used for the final simulation environment.

Map files are located in:

`src/f1tenth_gym_ros/maps/`

## 5.2 Simulation Configuration

The simulation configuration is located at:

`src/f1tenth_gym_ros/config/sim.yaml`

This file defines the simulation settings, including the selected map and other simulator parameters.

## 5.3 Map Demonstration

The following video demonstrates changing the simulation map:

[Change Map](videos/Change_Map.mp4)

---

# 6. Autonomous Driving Controllers

Several autonomous driving approaches are included in the project.

## 6.1 Gap Following

The Gap Following controller uses LiDAR scan data to identify available driving space and select a suitable steering direction.

Its main purpose is to:

- Process LiDAR measurements.
- Detect nearby obstacles.
- Identify free-space regions.
- Select a safe driving direction.
- Generate steering and speed commands.

Main source file:

`src/controllers/controllers/gap_node.py`

## 6.2 Pure Pursuit

Pure Pursuit is a path-following controller.

It uses a target waypoint ahead of the vehicle to calculate the steering command required to follow a predefined path.

Main source file:

`src/controllers/controllers/purepursuit_node.py`

## 6.3 PID Controller

The PID controller uses feedback control to reduce the difference between the desired and actual system response.

Main source file:

`src/controllers/controllers/pid_node.py`

## 6.4 Model Predictive Control

The MPC controller uses a prediction-based approach to calculate control actions while considering the vehicle model and future behavior.

Main source file:

`src/controllers/controllers/mpc_node.py`

## 6.5 RRT Path Planning

Rapidly-exploring Random Tree (RRT) is included as a sampling-based path-planning approach.

Main source file:

`src/controllers/controllers/rrt_node.py`

## 6.6 Time-to-Collision

The TTC controller uses the concept of time to collision to evaluate potential collision risks.

Main source file:

`src/controllers/controllers/ttc_node.py`

## 6.7 Opponent Controller

The opponent controller provides autonomous driving behavior for the other vehicles in the multi-vehicle simulation.

Main source file:

`src/controllers/controllers/opponent_node.py`

---

# 7. Multi-Vehicle Simulation

One of the main extensions of the project is the multi-vehicle racing simulation.

The simulation is configured to run four vehicles:

| Vehicle | Role |
|---|---|
| Ego | Main vehicle |
| Opponent 1 | Autonomous opponent |
| Opponent 2 | Autonomous opponent |
| Opponent 3 | Autonomous opponent |

The Ego vehicle is the main vehicle used for testing and evaluating the autonomous driving behavior.

The opponent vehicles use the opponent controller to operate in the same simulation environment.

The multi-vehicle setup makes it possible to study:

- Vehicle interaction.
- Autonomous driving behavior.
- Obstacle avoidance in a shared environment.
- Relative vehicle positions.
- Multi-agent simulation and visualization.

**Demonstration:**

[Two Robots Simulation](videos/Two_Robots.mp4)

---

# 8. Lap Counter Monitoring

A lap monitoring system was added to track vehicle progress during the racing simulation.

The system monitors the lap counts of the vehicles and publishes the information through a ROS 2 topic.

**ROS 2 Topic:**

`/competition/lap_counts`

The lap monitoring system is designed to:

- Track the progress of each vehicle.
- Count completed laps.
- Publish lap count information.
- Allow the user to monitor race progress from the terminal.

To inspect the lap counter, use:

```bash
ros2 topic echo /competition/lap_counts
```

To check whether the topic is available:

```bash
ros2 topic list
```

This feature provides a convenient way to observe race progress without relying only on RViz2.

---

# 9. Project Launch and Operation

A startup script named `runsim` was created to simplify the simulation workflow.

The script is located in the repository root directory.

## 9.1 Build the Workspace

Open a terminal and navigate to the project:

```bash
cd ~/F1Tenth-Repository
```

Source ROS 2 Humble:

```bash
source /opt/ros/humble/setup.bash
```

Build the workspace:

```bash
colcon build --symlink-install
```

Source the workspace:

```bash
source install/setup.bash
```

## 9.2 Launch the Simulation

Run the startup script:

```bash
./runsim
```

The script starts the simulation and the configured vehicle/controller processes.

## 9.3 Monitor Lap Counts

Open another terminal and run:

```bash
source /opt/ros/humble/setup.bash
source ~/F1Tenth-Repository/install/setup.bash

ros2 topic echo /competition/lap_counts
```

## 9.4 Stop the Simulation

Use:

`Ctrl + C`

The startup script handles the shutdown of the processes it manages.

---

# 10. Simulation Demonstrations

The repository includes demonstration videos documenting the development and testing process.

| Demonstration | Video |
|---|---|
| Install Dependencies | [Watch Video](videos/Install_Dependencies.mp4) |
| Install F1TENTH | [Watch Video](videos/Install_F1TENTH.mp4) |
| Launch Simulation | [Watch Video](videos/Launch_Simulation.mp4) |
| Teleoperation | [Watch Video](videos/Teleoperation.mp4) |
| Two Robots | [Watch Video](videos/Two_Robots.mp4) |
| Change Map | [Watch Video](videos/Change_Map.mp4) |
| Change Path | [Watch Video](videos/Change_Path.mp4) |
| Change Pose | [Watch Video](videos/Change_Pose.mp4) |

These videos demonstrate the installation, configuration, operation, and testing of the F1TENTH simulation.

---

# 11. Project Structure

The main repository structure is organized as follows:

```text
F1Tenth-Repository/
│
├── Laboratories/
│   ├── Lab_1.md
│   ├── Lab_2.md
│   ├── Lab_3.md
│   ├── Lab_4.md
│   ├── Lab_5.md
│   ├── Lab_6.md
│   ├── Lab_7.md
│   └── img/
│
├── src/
│   ├── controllers/
│   │   └── controllers/
│   │       ├── gap_node.py
│   │       ├── mpc_node.py
│   │       ├── opponent_node.py
│   │       ├── pid_node.py
│   │       ├── purepursuit_node.py
│   │       ├── race_monitor.py
│   │       ├── rrt_node.py
│   │       └── ttc_node.py
│   │
│   ├── f1tenth_gym_ros/
│   │   ├── config/
│   │   ├── launch/
│   │   ├── maps/
│   │   └── f1tenth_gym_ros/
│   │
│   ├── path_planning/
│   │   └── path_planning/
│   │       └── waypoint_recorder.py
│   │
│   └── waypoints/
│       └── levine_path.csv
│
├── img/
│   ├── bridge.png
│   ├── controllers.png
│   ├── path_planning.png
│   ├── repo.png
│   ├── single_agent.png
│   └── two_agents.png
│
├── videos/
│   ├── Change_Map.mp4
│   ├── Change_Path.mp4
│   ├── Change_Pose.mp4
│   ├── Install_Dependencies.mp4
│   ├── Install_F1TENTH.mp4
│   ├── Launch_Simulation.mp4
│   ├── Teleoperation.mp4
│   └── Two_Robots.mp4
│
├── runsim
├── README.md
└── README_es.md
```

---

# 12. Visual Documentation

## 12.1 Project Repository

![Project Repository](img/repo.png)

## 12.2 F1TENTH Simulation Bridge

![Simulation Bridge](img/bridge.png)

## 12.3 Autonomous Controllers

![Controllers](img/controllers.png)

## 12.4 Path Planning

![Path Planning](img/path_planning.png)

## 12.5 Single Vehicle Simulation

![Single Agent](img/single_agent.png)

## 12.6 Multi-Vehicle Simulation

![Two Agents](img/two_agents.png)

---

# 13. Results and Discussion

The project demonstrates the integration of the F1TENTH simulation environment with ROS 2 and the development of multiple autonomous driving components.

The main completed development areas include:

- ROS 2 Humble simulation environment.
- Multiple controller implementations.
- Map configuration and selection.
- Waypoint recording and path-planning functionality.
- Four-vehicle simulation configuration.
- Autonomous opponent behavior.
- Lap counter monitoring.
- Terminal-based simulation startup workflow.
- Video documentation of the development process.

The project provides a practical environment for studying autonomous racing and experimenting with different vehicle control strategies.

**Note:** Quantitative performance results, such as lap times, maximum speeds, and collision statistics, should be added only when supported by recorded experiment data.

---

# 14. Limitations and Future Improvements

Although the project provides a functional simulation and several autonomous driving components, there are opportunities for further development.

Possible future improvements include:

1. Improve autonomous driving stability.
2. Optimize controller parameters.
3. Improve obstacle detection and avoidance.
4. Develop more advanced multi-agent racing strategies.
5. Improve lap-time measurement and race statistics.
6. Add more detailed performance evaluation.
7. Test the project on additional maps.
8. Improve installation documentation for new computers.

The current project is intended for simulation and educational purposes. Its behavior has not been validated for deployment on a physical autonomous vehicle.

---

# 15. Conclusion

This project provided practical experience in autonomous vehicle simulation, ROS 2 development, vehicle control, path planning, and multi-agent systems.

Through seven laboratory exercises and the final project implementation, the F1TENTH simulation environment was extended with multiple controller implementations, a four-vehicle simulation configuration, and a lap counter monitoring system.

The project also established a structured workflow for launching the simulation, observing vehicle behavior, and documenting experimental results.

Overall, this project demonstrates the application of robotics and autonomous driving concepts through the F1TENTH platform.

---

# 16. Author Information

**Author:** Trương Phạm Gia Bảo  
**University:** Tongmyong University  
**Project:** F1TENTH Autonomous Racing Simulation  
**ROS Distribution:** ROS 2 Humble  
**Operating System:** Ubuntu 22.04 LTS

---

# 17. License and Attribution

This repository contains and extends components from the F1TENTH ecosystem.

Please retain the original license notices and attribution information associated with upstream packages and source code.

The project is intended for academic learning, simulation, and research purposes.
