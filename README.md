# F1TENTH Autonomous Racing Project

## 1. Project Overview

This project develops an autonomous racing system using the F1TENTH simulator and ROS 2 Humble.

The goal is to navigate a race track, avoid static obstacles, and overtake other autonomous vehicles.

## 2. Main Features

### 2.1 Follow-the-Gap Controller
- LiDAR-based obstacle detection.
- Identifies safe driving gaps.
- Selects steering direction and driving speed.
- Implements autonomous obstacle avoidance.

Source: `src/controllers/controllers/gap_node.py`

### 2.2 Static Obstacle Challenge
- Adds 5 static obstacles inside the race track.
- Tests autonomous obstacle avoidance.
- Evaluates consecutive laps without collisions.

### 2.3 Dynamic Obstacle Challenge – Overtaking
- Adds 3 additional robots.
- Places the robots consecutively, with 5 meters between them.
- Starts the Ego vehicle behind all three robots.
- Implements an opponent controller.
- Tests autonomous overtaking.

Source: `src/controllers/controllers/opponent_node.py`

### 2.4 Lap Counter and Lap Timer
- Counts completed laps for each vehicle.
- Measures lap times.
- Publishes competition statistics through ROS 2 topics.

Topics:
- `/competition/lap_counts`
- `/competition/lap_times`
- `/competition/collisions`

## 3. Final Test Results

The final simulation
E0F
