FROM ros:humble
ARG HOST_UID=1000
ARG HOST_GID=1000
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y \
      python3-matplotlib vim nano sudo mesa-utils libgl1-mesa-dri xauth ros-humble-desktop-full ros-humble-turtlesim \
 && rm -rf /var/lib/apt/lists/*
RUN set -e; \
    if ! getent group "$HOST_GID" >/dev/null; then groupadd -g "$HOST_GID" ubuntu; fi; \
    useradd -m -u "$HOST_UID" -g "$HOST_GID" -G sudo -s /bin/bash ubuntu; \
    echo 'source /opt/ros/humble/setup.bash' >> /home/ubuntu/.bashrc
ENV HOME=/home/ubuntu
ENV XDG_RUNTIME_DIR=/home/ubuntu/.runtime
WORKDIR /home/ubuntu
USER ubuntu
RUN mkdir -m 700 /home/ubuntu/.runtime
RUN /bin/bash -c 'source /opt/ros/humble/setup.bash && ros2 pkg prefix turtlesim'
RUN ln -s /curso /home/ubuntu/curso
RUN echo 'if [ -f ~/ros2_ws/install/local_setup.bash ]; then source ~/ros2_ws/install/local_setup.bash; fi' >> ~/.bashrc
CMD ["/bin/bash"]
