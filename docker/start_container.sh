#!/bin/bash

# Start the DeepStream container using recommended NVIDIA NGC image and flags.
# Read docs/deepstream_docker_setup.md for prerequisites!

# This sets up the host to allow GUI applications running inside the docker container
# to display windows on the host's X11 server by allowing local connections from any user
echo "Display number: $(ls /tmp/.X11-unix/ | wc -l)"
export DISPLAY=:$(ls /tmp/.X11-unix/ | wc -l)
xhost +local:root   # You should see output like this: "non-network local connections being added to access control list"

IMAGE_NAME="deepstream_inmind"
IMAGE_TAG="latest"

docker run -it \
    --network=host \
    --gpus all \
    --runtime=nvidia \
    --privileged \
    --device /dev/snd \
    --restart unless-stopped \
    -e DISPLAY=$DISPLAY \
    -v /dev/shm:/dev/shm --shm-size=1g \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    -v ../vision:/root/ds_ws \
    --hostname ds_inmind \
    --name ds_inmind \
    ${IMAGE_NAME}:${IMAGE_TAG} \
    /bin/bash