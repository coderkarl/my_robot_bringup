# Basic rpi5 ros2 setup

## SD Card rpi-imager
`sudo apt update && sudo apt install rpi-imager`
rpi5, Ubuntu 24.04 server

## rpi5
```
sudo apt update && sudo apt full-upgrade -y
sudo reboot
```

```
sudo apt update && sudo apt install -y locales software-properties-common curl
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
sudo add-apt-repository universe -y
```

```
export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F'"' '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.noble_all.deb"
sudo apt install -y /tmp/ros2-apt-source.deb
sudo apt update
```

```
sudo apt install -y ros-jazzy-ros-base
sudo apt install -y ros-dev-tools
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
```

- Do NOT do the following because it needs a venv
```
sudo apt install python3-pip
pip install flask opencv-python
```
- apt install
`sudo apt update && sudo apt install -y python3-flask python3-opencv`

## ros2 drivers and custom packages

### oak d camera (pro)
```
# -v3 for humble and jazzy (vs newer is just without vN)
sudo apt install ros-jazzy-depthai-ros-v3 # Current step on rpi5
echo 'SUBSYSTEM=="usb", ATTRS{idVendor}=="03e7", MODE="0666"' | sudo tee /etc/udev/rules.d/80-movidius.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
ros2 launch depthai_ros_driver_v3 driver.launch.py
```

### coderkarl my_robot_bringup
```
mkdir -p mowpi_ws/src
cd mowpi_ws/src
git clone https://github.com/coderkarl/my_robot_bringup.git



cd ~/mowpi_ws/src/oak_web_streamer
git init
git add -A
git commit -m "Initial commit: OAK-D MJPEG web streamer for ROS2"
git remote add origin https://github.com/coderkarl/oak_web_streamer.git
git branch -M main
git push -u origin main