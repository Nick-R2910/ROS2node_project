# SPDX-FileCopyrightText: 2026 Ryota Furutani
# SPDX-License-Identifier: BSD-3-Clause

import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from nav_msgs.msg import Odometry

class OdometryNode(Node):
    def __init__(self):
        super().__init__('odometry_node')
        # ロボットのパラメータ
        self.wheel_radius = 0.05
        self.wheel_base = 0.30

        # ロボットの現在位置・姿勢
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # 前回の車輪角度
        self.prev_left = None
        self.prev_right = None

        # Publisher
        self.publisher = self.create_publisher(Odometry,'/odom',10)

        # Subscriber
        self.subscription = self.create_subscription(JointState,'/joint_states',self.joint_state_callback,10)

    def joint_state_callback(self, msg):
        # 左右の車輪の角度を取得
        left = msg.position[msg.name.index('left_wheel')]
        right = msg.position[msg.name.index('right_wheel')]

        # 初回は前回値を保存する
        if self.prev_left is None:
            self.prev_left = left
            self.prev_right = right
            return

        # 車輪の回転角度の変化量
        dphi_left = left - self.prev_left
        dphi_right = right - self.prev_right
        self.prev_left = left
        self.prev_right = right

        # 左右の車輪の移動距離
        ds_left = self.wheel_radius * dphi_left
        ds_right = self.wheel_radius * dphi_right

        # ロボット中心の移動距離
        ds = (ds_right + ds_left) / 2.0

        # ロボットの回転角度
        dtheta = (ds_right - ds_left) / self.wheel_base

        # 姿勢の中点を使って位置を更新
        theta_mid = self.theta + dtheta / 2.0
        self.x += ds * math.cos(theta_mid)
        self.y += ds * math.sin(theta_mid)
        self.theta += dtheta

        # Odometryメッセージ作成
        odom = Odometry()
        odom.header.stamp = self.get_clock().now().to_msg()
        odom.header.frame_id = 'odom'
        odom.child_frame_id = 'base_link'

        # 位置
        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y
        odom.pose.pose.position.z = 0.0

        # 姿勢（Quaternion）
        odom.pose.pose.orientation.x = 0.0
        odom.pose.pose.orientation.y = 0.0
        odom.pose.pose.orientation.z = math.sin(self.theta / 2.0)
        odom.pose.pose.orientation.w = math.cos(self.theta / 2.0)

        # 速度
        # 今回は仮想エンコーダの更新周期を使用
        dt = 1
        odom.twist.twist.linear.x = ds / dt
        odom.twist.twist.angular.z = dtheta / dt

        # Publish
        self.publisher.publish(odom)

def main(args=None):
    rclpy.init(args=args)
    node = OdometryNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()