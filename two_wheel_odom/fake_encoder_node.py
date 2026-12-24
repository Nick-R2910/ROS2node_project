# SPDX-FileCopyrightText: 2026 Ryota Furutani
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class FakeEncoderNode(Node):
    def __init__(self):
        super().__init__('fake_encoder_node')

        # 仮想車輪の角速度 [rad/s]
        self.left_velocity = 5.0
        self.right_velocity = 5.0

        # 車輪の現在角度 [rad]
        self.left_position = 0.0
        self.right_position = 0.0

        # 更新周期
        self.dt = 1

        # Publisher
        self.publisher = self.create_publisher(JointState,'/joint_states',10)

        # Timer
        self.timer = self.create_timer(self.dt,self.timer_callback)

    def timer_callback(self):
        # 車輪の角度を更新
        self.left_position += self.left_velocity * self.dt
        self.right_position += self.right_velocity * self.dt

        # JointStateメッセージを作成
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['left_wheel','right_wheel']
        msg.position = [self.left_position,self.right_position]
        msg.velocity = [self.left_velocity,self.right_velocity]

        # Publish
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = FakeEncoderNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()