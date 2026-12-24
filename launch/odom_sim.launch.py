import launch
import launch_ros.actions

def generate_launch_description():
    fake_encoder_node = launch_ros.actions.Node(
        package='two_wheel_odom',      #パッケージの名前を指定
        executable='fake_encoder_node',  #実行するファイルの指定
        )
    odometry_node = launch_ros.actions.Node(
        package='two_wheel_odom',
        executable='odometry_node',
        output='screen'       #ログを端末に出すための設定
        )
    return launch.LaunchDescription([fake_encoder_node, odometry_node])
