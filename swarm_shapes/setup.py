from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'swarm_shapes'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ved_oswal',
    maintainer_email='ved_oswal@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'square = swarm_shapes.square_bot:main',
            'hexagon = swarm_shapes.hexagon_bot:main',
            'pentagon= swarm_shapes.pentagon_bot:main',
            'circle =swarm_shapes.circle_bot:main',
        ],
    },
)
