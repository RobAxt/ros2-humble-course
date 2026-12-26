from setuptools import setup

setup(
    name='avances',
    version='0.1.0',
    packages=['avances'],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/avances']),
        ('share/avances', ['package.xml']),
    ],
    entry_points={'console_scripts': ['mover = avances.mover:main']},
)
