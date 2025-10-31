# DeepStream 8.0 Docker Setup for Ubuntu 24.04 (dGPU / x86)  
_Developer: Wael — Robotics & Vision environment_  

## Overview  
This document lists the prerequisites and step‑by‑step instructions for getting DeepStream 8.0 up and running inside the official NVIDIA container image, on an Ubuntu 24.04 host with an NVIDIA GPU (dGPU). The chosen image includes development tools (Graph Composer / Triton etc.). Once set up, you can build and debug DeepStream apps in C++/Python inside the container.

## Prerequisites (Host)  
Before pulling and running the Docker container, ensure the host system is ready:

1. **Operating System**  
   - Ubuntu 24.04 LTS (x86_64) with discrete NVIDIA GPU (dGPU).
   - Ensure Secure Boot is disabled (some driver/CUDA modules might fail with Secure Boot enabled).  

2. **NVIDIA GPU Driver**  [Double check with inmind IT]
   - Install a supported NVIDIA driver version. According to the official docs for DeepStream 8.0, the host drivers for dGPU require at least driver version 570.133.20.  
   - 580.95.05 should be fine (just ensure `nvidia-smi` works and you can see your GPU).
     ```bash
     nvidia-smi
     ```

3. **Docker Engine**  
   - Install Docker Engine (docker‑ce) following the official Docker docs for Ubuntu.  
   - After installation, you may want to enable running docker commands without `sudo` (add your user to `docker` group) and reboot or log out/login (Check docker post-installation commands on official docker website).

4. **NVIDIA Container Toolkit**  
   - Install the NVIDIA Container Toolkit (replacement for `nvidia‑docker2`), which provides GPU access inside docker containers.
   - Run the provided script to automate the install or check official [nvidia-container-toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)

     ```bash
     ./scripts/nvidia_container_toolkit_install.sh
     ```

   - You can review or edit the script here: [nvidia_container_toolkit_install.sh](./scripts/nvidia_container_toolkit_install.sh)

5. **User Login to NVIDIA NGC (nvcr.io)**  
   - Create an [NGC](https://catalog.ngc.nvidia.com/) account and generate an API key (Setup - Keys/Secrets - Generate API Key) 
   - Login to the NVIDIA container registry (to be able to pull safely):  
     ```bash
     docker login nvcr.io  
     # username: $oauthtoken  
     # password: <YOUR_NGC_API_KEY>  
     ```  

6. **Host X/Display Configuration (for UI / GPU display)**  
   - If you plan to run apps inside container that use the host display (show windows, use OpenGL):  
     ```bash
     export DISPLAY=:0
     xhost +
     ```  
   - Mount `/tmp/.X11-unix:/tmp/.X11-unix` and set `DISPLAY=$DISPLAY` when launching the container.  

## Pulling & Running the DeepStream Container  
Once prerequisites are satisfied, pull and run the DeepStream image:

_Image used: `nvcr.io/nvidia/deepstream:8.0-gc-triton-devel`_

This Image provide a comprehensive dev toolkit, you can check [Deepstream Docker Containers Official](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/deepstream?version=8.0-triton-dgx-spark)

```bash
docker pull nvcr.io/nvidia/deepstream:8.0-gc-triton-devel
```

Run the container (example command):

```bash
export DISPLAY=:0  
xhost +  
docker run -it --rm --network host --gpus all   -e DISPLAY=$DISPLAY   --device /dev/snd   -v /tmp/.X11-unix/:/tmp/.X11-unix   nvcr.io/nvidia/deepstream:8.0-gc-triton-devel
```

### Notes  
- `--gpus all` enables GPU devices.  
- `--network host` simplifies networking.  
- `--device /dev/snd` if you need audio support.  
- Mounting X11 socket allows GUI + GPU display if needed.  

## Inside the Container: Additional Setup  
- Once inside, you may run sample apps from `/opt/nvidia/deepstream/deepstream-8.0/`.  
- To install extra GStreamer plugins or `ffmpeg`:
  ```bash
  apt-get update && apt-get install -y     gstreamer1.0-libav gstreamer1.0-plugins-good     gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly     ffmpeg
  ```  
- Verify GPU access:
  ```bash
  nvidia-smi
  ```

## Dockerfile Example (Custom Dev Kit)
If you wish to extend the base image:

```dockerfile
FROM nvcr.io/nvidia/deepstream:8.0-gc-triton-devel  
COPY myapp /root/apps/myapp  
ENV NVIDIA_DRIVER_CAPABILITIES ${NVIDIA_DRIVER_CAPABILITIES},video  
```

## Common Pitfalls / Tips  
- Make sure host driver is compatible with CUDA 12.8.  
- Verify `nvidia-container-toolkit` works on Ubuntu 24.04.  
- If you see `nvml error: driver not loaded`, check driver/toolkit installation.  
- Use `--privileged` or `--device` flags if additional access is needed.  
- Mount workspaces for ROS2 integration.  
- Keep host system updated and reboot after driver installs.

## Summary  
✅ Host: Ubuntu 24.04 + NVIDIA Driver ≥ 570  
✅ Docker CE + NVIDIA Container Toolkit  
✅ NGC login + Pull DeepStream 8.0 image  
✅ Run container with `--gpus all` and display mounts  
✅ Inside container: verify `nvidia-smi` and optional GStreamer plugins installed  

---
© 2025 Wael — DeepStream 8.0 Setup Guide