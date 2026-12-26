from pathlib import Path
from launch import LaunchDescription
from launch.actions import ExecuteProcess


def generate_launch_description():
    base = Path(__file__).parent
    return LaunchDescription([
        ExecuteProcess(cmd=['python3', str(base / 'medida.py'), '--ros-args',
                            '--params-file', str(base / 'sensor.yaml'),
                            '-r', '__ns:=/' + zona, '-r', 'lectura:=distancia'])
        for zona in ('este', 'oeste')
    ])
