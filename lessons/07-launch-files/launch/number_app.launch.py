from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    ld=LaunchDescription() #create a LaunchDescriptor object that will contain all the actions to be launched

    param_config=os.path.join(get_package_share_directory("my_robot_bringup"),
                                "config","number_app.yaml") #get the path to the yaml file
    number_publisher=Node( #create a node action, that defines how the node should be launched
        package="my_py_pkg",
        executable="number_publisher",
        name="my_number_publisher", #remapped node name
        remappings=[("/number","/my_number")] #remapping topic name
        # parameters=[
        #     {"number": 6}
        #     {"timer_period": 1.5}
        # ]   
        parameters=[param_config] #load parameters from the yaml file 

    )

    number_counter=Node(
        package="my_py_pkg",
        executable="number_counter",
        name="my_number_counter",
        remappings=[("/number","/my_number")]
    )

    #add the node actions to the launch description; ROS2 will execute this action when the launch file is run 
    ld.add_action(number_publisher)
    ld.add_action(number_counter)

    return ld #return the completed launch description so ROS2 knows which nodes and actions to execute