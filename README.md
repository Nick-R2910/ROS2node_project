# **ROS2node_project**
このリポジトリはロボットシステム学の課題として作成したものです

## 概要
これは二輪ロボットの自己位置推定のオドメトリをパブリッシュするパッケージです。\
このパッケージは2つのノードに分かれていて、`fake_encoder_node.py`は仮想の数値を用いてオドメトリを動かすために用いる\
シミュレーション用の仮想エンコーダのノードです。\
`odometry_node.py`は`fake_encoder_node.py`や実際のエンコーダからのデータをサブスクライブして二輪ロボットの自己位置推定を行いその結果をパブリッシュするノードです。

## ＜使用方法＞
以下のコマンドを実行する
```bash
ros2 launch two_wheel_odom odom_sim.launch.py
```
別のターミナルを開き、以下のコマンドを実行する
```bash
ros2 topic echo /odom
```
`fake_encoder_node.py`で設定した条件で計算した位置、速度、姿勢を設定した更新時間で断続的にパブリッシュする\
位置と姿勢だけを表示したい場合は以下のコマンドを実行する
```bash
ros2 topic echo /odom --field pose.pose
```
速度情報も表示したい場合は以下のコマンドを実行する
```bash
ros2 topic echo /odom --field twist.twist
```

# fake_encoder_node.py
![test](https://github.com/Nick-R2910/ROS2node_project/actions/workflows/test.yml/badge.svg)
仮想の数値を用いてオドメトリを動かすために用いる\
シミュレーション用の仮想エンコーダのノードです\
＜使用方法＞\
`self.left_velocity = 5.0`\
`self.right_velocity = 5.0`\
の値を変えることで左右の車輪の角速度[rad/s]を変更できます。\
また、\
`self.dt = 1`\
の値を変えることで更新時間[s]を変更できます。
# odometry_node.py
![test](https://github.com/Nick-R2910/ROS2node_project/actions/workflows/test.yml/badge.svg)
`fake_encoder_node.py`や実際のエンコーダからのデータをサブスクライブして二輪ロボットの自己位置推定を行いその結果をパブリッシュするノードです。\
＜実行例＞\
条件：左右の車輪の各速度＝5.0[rad/s]、更新時間＝1[s]
```bash
$ ros2 topic echo /odom
header:
  stamp:
    sec: 1798124382
    nanosec: 749012553
  frame_id: odom
child_frame_id: base_link
pose:
  pose:
    position:
      x: 1.5
      y: 0.0
      z: 0.0
    orientation:
      x: 0.0
      y: 0.0
      z: 0.0
      w: 1.0
  covariance:
  - 0.0
  - 0.0
  - 0.0
　　 ↓
  twist:
  twist:
    linear:
      x: 0.25
      y: 0.0
      z: 0.0
    angular:
      x: 0.0
      y: 0.0
      z: 0.0
  covariance:
  - 0.0
  - 0.0
  - 0.0
　　 ↓
```
   
## インストール方法
```bash
cd ~
git clone git@github.com:Nick-R2910/ROS2node_project.git
cd robosys_ws
```

## 必要なソフトウェア

- Python

## テスト環境

- Ubuntu 24.04 LTS

## 著作権とライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Ryota Furutani

