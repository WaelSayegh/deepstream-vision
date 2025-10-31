# Docker Dev Deepstream 8.0

ARG BASE_IMAGE=nvcr.io/nvidia/deepstream:8.0-gc-triton-devel
FROM ${BASE_IMAGE}
ARG UID=1000
ARG GID=1000
ENV DEBIAN_FRONTEND=noninteractive \
    NVIDIA_DRIVER_CAPABILITIES=all

# Install extra packages
ADD ./docker/scripts/install_extra_packages.sh /scripts/install_extra_packages.sh
RUN /scripts/install_extra_packages.sh

# Install multimedia dependencies not bundled by default in DS 8.0 via external script
ADD ./docker/scripts/install_media_deps.sh /scripts/install_media_deps.sh
RUN /scripts/install_media_deps.sh

# No explicit user creation; container will run as root.
ENV HISTFILE="/root/.bash_history"
WORKDIR /root/ds_ws/

# Default command: open a shell. Override with your app entrypoint/cmd.
CMD ["/bin/bash"]
