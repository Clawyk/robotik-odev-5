import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    # Bonus: Parametreleri YAML dosyasindan okuma
    yaml_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'kaplumbaga_params.yaml',
    )

    # Komut satiri argumanlari (hiz1 ve hiz2)
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='2.0',
        description='kt1 namespace kaplumbagasinin lineer hizi',
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.5',
        description='kt2 namespace kaplumbagasinin lineer hizi',
    )

    # 1. Turtlesim simulatoru (kt1 namespace)
    turtlesim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim',
    )

    # 2. Turtlesim simulatoru (kt2 namespace)
    turtlesim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim',
    )

    # 1. Hareket dugumu (kt1 namespace)
    # YAML'dan tum parametreler okunur, hiz1 argumani linear_hiz parametresini gunceller
    daire_kt1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        parameters=[
            yaml_dosyasi,
            {
                'linear_hiz': ParameterValue(
                    LaunchConfiguration('hiz1'), value_type=float
                ),
            },
        ],
    )

    # 2. Hareket dugumu (kt2 namespace)
    # YAML'dan tum parametreler okunur, hiz2 argumani linear_hiz parametresini gunceller
    daire_kt2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        parameters=[
            yaml_dosyasi,
            {
                'linear_hiz': ParameterValue(
                    LaunchConfiguration('hiz2'), value_type=float
                ),
            },
        ],
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        turtlesim_kt1,
        turtlesim_kt2,
        daire_kt1,
        daire_kt2,
    ])
