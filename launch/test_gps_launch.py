from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    ld = LaunchDescription()

    use_sim_time = LaunchConfiguration('use_sim_time')
    ld.add_action(DeclareLaunchArgument(
        'use_sim_time', default_value='true',
        description='Use the /clock topic for bag playback'))

    config_dir = os.path.join(
        get_package_share_directory('my_robot_bringup'),
        'config')
    gps_params = os.path.join(config_dir, 'gps.yaml')
    gps_fusion_node = Node(
        package="mowpi_comm2",
        executable="gps_fusion",
        output="screen",
        emulate_tty=True,
        parameters=[gps_params, {'use_sim_time': use_sim_time}],
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        output="screen",
        emulate_tty=True,
        parameters=[{'use_sim_time': use_sim_time}]
    )
    ld.add_action(rviz_node)

    ld.add_action(gps_fusion_node)
    
    return ld
