#!/bin/bash

dir=~
[ "$1" != "" ] && dir="$1"  # 引数があればワークスペースの場所を変更
cd "$dir/robosys_ws"
source /opt/ros/jazzy/setup.bash

echo "===== Build ====="
colcon build --packages-select two_wheel_odom
source install/setup.bash

echo "===== Launch fake encoder ====="
timeout 10 ros2 run two_wheel_odom fake_encoder > /tmp/encoder.log 2>&1 &
encoder_pid=$!

echo "===== Launch odometry ====="
timeout 10 ros2 run two_wheel_odom odometry > /tmp/odom.log 2>&1 &
odom_pid=$!
sleep 3

echo "===== Check topics ====="
ros2 topic list > /tmp/topics.log
cat /tmp/topics.log

echo "===== Check encoder ====="
ros2 topic echo /joint_states --once > /tmp/joint_states.log 2>&1
cat /tmp/joint_states.log

echo "===== Check odometry ====="
ros2 topic echo /odom --once > /tmp/odom_check.log 2>&1
cat /tmp/odom_check.log

echo "===== Cleanup ====="
kill $encoder_pid $odom_pid 2>/dev/null || true

echo "===== Test finished ====="