from launch import LaunchDescription
from launch_ros.actions import Node
from numpy import number
from math import pi

from ament_index_python.packages import get_package_share_directory
import os

from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    ld = LaunchDescription()
    
    rplidar_launch = IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                get_package_share_directory('my_robot_bringup') + '/launch/rplidar_a3.launch.py')
    )
    
    ublox_gps_launch = IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                get_package_share_directory('my_robot_bringup') + '/launch/ublox_gps_launch.py')
    )
    
    avoid_obs_launch = IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                get_package_share_directory('nav_sim') + '/launch/sim_avoid_obstacles2.launch.py')
    )
    
    nxp_node = Node(
        package="nxp_imu",
        executable="nxp_imu",
        output="screen",
        emulate_tty=True,
    )
    
    mowpi_node = Node(
        package="mowpi_comm2",
        executable="mowpi_comm",
        output="screen",
        emulate_tty=True,
    )
    
    config_dir = os.path.join(
        get_package_share_directory('my_robot_bringup'),
        'config') 
    gps_params = os.path.join(config_dir, 'gps.yaml')
    gps_fusion_node = Node(
        package="mowpi_comm2",
        executable="gps_fusion",
        output="screen",
        emulate_tty=True,
        parameters=[gps_params],
    )

    cam_tf = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        output="screen",
        emulate_tty=True,
        parameters=[{
            "x": 0.2,
            "y": 0.0,
            "z": 0.4,
            "roll": 90.0,
            "pitch": 0.0,
            "yaw": 90.0,
            "frame_id": "base_link",
            "child_frame_id": "arducam",
        }],
    )

    usb_camera_node = Node(
        package="usb_cam",
        executable="usb_cam_node_exe",
        name="usb_camera",
        output="screen",
        emulate_tty=True,
        remappings=[
            ("image_raw", "/usb_camera/image_raw"),
            ("camera_info", "/usb_camera/camera_info"),
        ],
        parameters=[{
            "video_device": "/dev/cam_arducam",
            "frame_id": "arducam",
            "image_width": 1280,
            "image_height": 800,
            "framerate": 10.0,
            "pixel_format": "mjpeg2rgb",
        }],
    )

    usb_camera_compressed_node = Node(
        package="image_transport",
        executable="republish",
        name="usb_camera_republish",
        output="screen",
        emulate_tty=True,
        arguments=["raw", "compressed"],
        remappings=[
            ("in", "/usb_camera/image_raw"),
            ("out", "/usb_camera/image"),
        ],
    )
    
    # The map is only published once when activated, and scan_sim_launch misses it
    ld.add_action(rplidar_launch)
    #ld.add_action(nxp_node)
    ld.add_action(ublox_gps_launch)
    ld.add_action(mowpi_node)
    ld.add_action(gps_fusion_node)
    ld.add_action(cam_tf)
    ld.add_action(usb_camera_node)
    ld.add_action(usb_camera_compressed_node)

    #ld.add_action(avoid_obs_launch)
    
    return ld
