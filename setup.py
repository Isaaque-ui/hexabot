from setuptools import setup

package_name = 'hexabot'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hexabot',
    maintainer_email='your_email@example.com',
    description='Hexabot robot control package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'teleop_keyboard = hexabot.teleop.teleop_keyboard:main',
            'motor_controller = hexabot.motor.motor_controller:main',
            'encoder_publisher = hexabot.encoder.encoder_publisher:main',
        ],
    },
)

