# Lesson 08 – URDF Robot Description

## Overview

Created a URDF (Unified Robot Description Format) model of a three-wheeled robot using XML. This activity explores how robot structures are represented using links and joints.

## Robot Components

- **Base Link:** Root link of the robot.
- **Chassis:** Rectangular body represented using box geometry.
- **Drive Wheels:** Two cylindrical wheels connected using continuous joints.
- **Caster Wheel:** Spherical wheel attached using a fixed joint.

## Concepts Covered

- URDF structure and XML syntax
- Links and joints
- Fixed and continuous joints
- Visual geometry (Box, Cylinder, Sphere)
- Materials and RGBA colours
- Origins, positioning and RPY orientation
- Robot visualization using RViz

## Robot Visualization

The three-wheeled robot was visualized in RViz using the `urdf_tutorial` package.

![Three-Wheeled Robot Visualization](screenshots/rviz_visualization.png)

## Execution

```bash
ros2 launch urdf_tutorial display.launch.py model:=$(pwd)/3_wheel_bot.urdf
```

## Tools & Technologies

- ROS 2 Jazzy
- URDF / XML
- RViz2
- Ubuntu 24.04
