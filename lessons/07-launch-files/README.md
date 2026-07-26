# Lesson 07: ROS 2 Launch Files

## Objective

Learn how to launch and configure multiple ROS 2 nodes using launch files while applying topic remapping, loading parameters from YAML configuration files, and organizing applications into reusable launch descriptions.

---

## Concepts Covered

- Python launch files
- XML launch files
- Including launch files
- Launching multiple nodes
- Topic remapping
- Loading parameters from YAML files
- ROS 2 configuration files

---

## Project Structure

```text
launch/
├── number_app.launch.py
├── number_app.launch.xml
└── number_app_include.launch.xml

config/
└── number_app.yaml
```

---

## Launch Files

### Python Launch File

- Launches multiple ROS 2 nodes.
- Loads parameters from a YAML configuration file.
- Applies topic remapping.
- Demonstrates programmatic launch descriptions using the ROS 2 Launch API.

### XML Launch File

- Launches the same application using XML syntax.
- Demonstrates parameter loading and topic remapping.
- Provides a concise, declarative way to configure ROS 2 applications.

### Including Launch Files

Demonstrates how one launch file can include another, allowing launch configurations to remain modular and reusable.

---

## Python vs XML Launch Files

| Python Launch Files | XML Launch Files |
|---------------------|------------------|
| Programmatic and highly flexible | Simple and declarative |
| Supports conditions, loops, variables, and complex logic | Easy to read and maintain |
| Suitable for complex robotics applications | Suitable for simple and static launch configurations |
| Commonly used when advanced customization is required | Often preferred when readability and maintainability are the priority |

Both formats are officially supported in ROS 2. Python launch files provide greater flexibility, while XML launch files offer a cleaner syntax for straightforward applications.

---

## Configuration File

The node parameters are stored in:

```text
config/number_app.yaml
```

Using YAML files separates configuration from source code, making applications easier to configure and maintain.

---

## Running the Launch Files

### Python Launch File

```bash
ros2 launch my_robot_bringup number_app.launch.py
```

### XML Launch File

```bash
ros2 launch my_robot_bringup number_app.launch.xml
```

---

## Key Takeaways

- Launch files simplify starting multiple ROS 2 nodes with a single command.
- YAML configuration files allow parameters to be managed separately from source code.
- Topic remapping can be configured directly within launch files.
- Python launch files offer powerful scripting capabilities for complex applications.
- XML launch files provide a clean and maintainable way to describe launch configurations.
- Launch file inclusion encourages modular and reusable ROS 2 applications.