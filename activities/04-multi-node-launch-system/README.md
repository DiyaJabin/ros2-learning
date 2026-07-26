# Activity 04 - Multi-Node Robot News Station

## Overview

This activity demonstrates how ROS 2 launch files can be used to start and coordinate multiple nodes simultaneously.

Five independent robot news station nodes are launched together, each publishing messages with a unique robot name. A single smartphone node subscribes to the shared topic and receives news updates from every robot.

This example illustrates how launch files simplify the deployment of distributed ROS 2 applications by managing multiple nodes from a single command.

---

## Concepts Covered

- Launching multiple ROS 2 nodes simultaneously
- XML launch files
- Node naming
- Parameter loading from YAML files
- Multi-publisher architecture
- Single subscriber receiving data from multiple publishers

---

## Project Structure

```
04-multi-node-launch-system/
│
├── bringup/
│   ├── launch/
│   │   └── robot_news_station_app.launch.xml
│   └── config/
│       └── robot_news_station.yaml
│
├── publisher/
│   └── python/
│       └── robot_news_station.py
│
├── subscriber/
│   └── python/
│       └── smartphone.py
│
├── screenshots/
│   ├── rqt_graph.png
│   └── terminal_demo.png
│
└── README.md
```

---

## How It Works

The launch file starts:

- Five instances of the `robot_news_station` node
- One `smartphone` subscriber node

Each publisher is assigned a unique robot name through parameters loaded from a YAML configuration file.

All publishers send messages to the same `/robot_news` topic, while the smartphone node subscribes once and receives messages from every robot.

---

## Communication Flow

```
Robot News Station (RYAN)  ─┐
Robot News Station (ROZZ)  ─┤
Robot News Station (KEN)   ─┤
Robot News Station (HARRY) ─┤──► /robot_news ───► Smartphone
Robot News Station (EVAN)  ─┘
```

---

## Running the Launch File

```bash
ros2 launch robot_news_station_bringup robot_news_station_app.launch.xml
```

---

## Output

The smartphone node continuously receives news messages from all launched robot news stations.

Example:

```
Smartphone received: Hello, this is RYAN from the robot news station!
Smartphone received: Hello, this is EVAN from the robot news station!
Smartphone received: Hello, this is KEN from the robot news station!
```

---

## Demonstration

### System Architecture

<p align="center">
  <img src="screenshots/rqt_graph.png" width="850"/>
</p>

---

### Terminal Output

<p align="center">
  <img src="screenshots/terminal_demo.png" width="900"/>
</p>

---

## Key Takeaways

- Launch files simplify the execution of multi-node ROS 2 applications.
- Multiple instances of the same node can be launched with different parameter values.
- YAML configuration files keep launch files clean and make parameters easy to manage.
- A single subscriber can receive messages from multiple publishers on the same topic.