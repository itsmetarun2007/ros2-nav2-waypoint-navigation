# ROS 2 Nav2 – Autonomous Waypoint Navigation

A ROS 2-based autonomous navigation project implementing sequential waypoint navigation using **Navigation2 (Nav2)** and the **Nav2 Simple Commander API**.

The project uses a TurtleBot3 Waffle mobile robot in Gazebo simulation to navigate through a predefined sequence of target positions using ROS 2.

## Project Overview

Autonomous navigation is an essential capability of mobile robots. This project explores how ROS 2 Navigation2 can be used to move a robot between multiple predefined locations without manually controlling its movement.

Using Python and the `BasicNavigator` interface, the robot receives a sequence of navigation goals and attempts to reach them autonomously.

## Technologies & Tools

| Technology | Application |
|---|---|
| ROS 2 Jazzy | Robot middleware |
| Navigation2 (Nav2) | Autonomous navigation |
| Nav2 Simple Commander | Python navigation interface |
| Gazebo Sim | Robot simulation |
| TurtleBot3 Waffle | Mobile robot platform |
| SLAM Toolbox | Environment mapping |
| RViz2 | Navigation visualization |
| Python 3 | Navigation programming |

## Key Features

- Autonomous waypoint navigation.
- Sequential execution of multiple navigation goals.
- Initial robot pose configuration.
- Pose generation using `geometry_msgs/PoseStamped`.
- Euler-to-quaternion orientation conversion.
- Navigation task monitoring.
- Navigation result reporting.

## Project Structure

```text
ros2-nav2-waypoint-navigation/
│
├── README.md
├── nav2_test.py
├── .gitignore
├── LICENSE
│
└── images/
    ├── gazebo_simulation.png
    ├── rviz_navigation.png
    └── ros2_node_graph.png
```

## Navigation Waypoints

The current implementation contains four predefined navigation goals.

| Goal | X Position (m) | Y Position (m) | Orientation (Yaw) |
|---|---:|---:|---:|
| Waypoint 1 | 3.5 | 1.0 | 1.57 rad |
| Waypoint 2 | 2.0 | 2.5 | 3.14 rad |
| Waypoint 3 | 0.5 | 1.0 | -1.57 rad |
| Waypoint 4 | 0.0 | 0.0 | 0.0 rad |

All waypoint positions are defined relative to the `map` coordinate frame.

## How It Works

1. Initialize the ROS 2 client library.
2. Create a Nav2 `BasicNavigator` instance.
3. Define the robot's initial pose.
4. Convert Euler yaw angles into quaternion orientations.
5. Set the initial pose for localization.
6. Wait until the Navigation2 stack becomes active.
7. Define multiple navigation goals.
8. Pass the goals to the waypoint follower.
9. Monitor navigation task completion.
10. Retrieve the final navigation result.

## Prerequisites

- Ubuntu with ROS 2 Jazzy.
- Navigation2 packages.
- Nav2 Simple Commander.
- Gazebo Sim.
- TurtleBot3 Waffle simulation.
- A configured map and localization system.
- Python 3 and required ROS 2 Python packages.

## Running the Project

### 1. Source ROS 2

```bash
source /opt/ros/jazzy/setup.bash
```

### 2. Launch the Robot Simulation

Start the TurtleBot3 Waffle simulation in Gazebo.

### 3. Start Navigation2

Launch the configured Nav2 stack with localization and a valid map.

### 4. Execute the Python Script

```bash
python3 nav2_test.py
```

The robot will attempt to navigate through the four predefined waypoints sequentially.

**Note:** The simulation, localization and Navigation2 stack must be running before executing the Python script.

## Screenshots
## Project Screenshots

### 1. Gazebo Simulation – LiDAR Visualization

The TurtleBot3 Waffle robot operating in the Gazebo simulation environment with LiDAR visualization.

![Gazebo LiDAR Visualization](images/gazebo_lidar_visualization.png)

### 2. RViz2 – Navigation Visualization

Visualization of the robot and its navigation environment using RViz2.

![RViz2 Navigation](images/rviz2_navigation_visualization.png)

### 3. ROS 2 Node Graph

ROS 2 node graph showing the communication structure of the navigation system.

![ROS 2 Node Graph](images/ros2_node_graph.png)

### 4. ROS 2 Terminal – Navigation Output

Terminal output showing ROS 2 navigation nodes, topics and system information.

![ROS 2 Terminal](images/terminal_ros2_navigation.png)

### Gazebo Simulation

<!-- Add Gazebo screenshot here -->

### RViz2 Navigation

<!-- Add RViz2 screenshot here -->

### ROS 2 Node Graph

<!-- Add ROS 2 node graph screenshot here -->

## Future Improvements

- Dynamic waypoint selection.
- Improved navigation feedback.
- Navigation failure detection and recovery.
- Autonomous exploration.
- SLAM-based mapping integration.
- Dynamic goal generation.
- Improved mission planning.

## Author

**Tarun V**

B.Tech Mechatronics Engineering  
Sri Manakula Vinayagar Engineering College

GitHub: [@itsmetarun2007](https://github.com/itsmetarun2007)

## License

This project is licensed under the MIT License.

