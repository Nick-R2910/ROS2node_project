import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'two_wheel_odom'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ryota Furutani',
    maintainer_email='f102ryo405@gmail.com',
    description='a package for assignment',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'fake_encoder = two_wheel_odom.fake_encoder_node:main',
            'odometry = two_wheel_odom.odometry_node:main',
        ],
    },
)
