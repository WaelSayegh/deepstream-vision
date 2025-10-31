# CUDA and PyTorch Setup on Ubuntu 24.04

This guide explains how to set up **CUDA** and **PyTorch** on Ubuntu 24.04, including environment creation and verification steps.

---

## Python Environment Setup

### 1. Install Python 3 and the venv module

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

### 2. Create a Python virtual environment

Pick a folder for your project and create a virtual environment:

```bash
mkdir -p ~/projects/myenv
cd ~/projects/myenv
python3 -m venv venv
```

### 3. Activate the environment

```bash
source venv/bin/activate
```

### 4. Upgrade pip and install essentials

```bash
pip install --upgrade pip setuptools wheel
```

### 5. Install PyTorch and related packages

```bash
pip install torch torchvision torchaudio
```

---

## Installing CUDA

### 1. Check your GPU

```bash
lspci | grep -i nvidia
```

If you see NVIDIA hardware listed, proceed.

### 2. Verify NVIDIA driver installation

Make sure a compatible NVIDIA driver is installed (IT should handle this part):

```bash
nvidia-smi
```

You should see driver information and GPU usage.

### 3. Install CUDA Toolkit

You can install via Ubuntu packages or use the NVIDIA installer.

#### Option 1 – Ubuntu repository (Automatic cuda version)

```bash
sudo apt install -y nvidia-cuda-toolkit-{version}
```

#### Option 2 – NVIDIA official installer

Visit: [CUDA Toolkit Installer](https://developer.nvidia.com/cuda-downloads?target_os=Linux)

Follow the instructions for your distribution. (deb local)
No need to run the "driver installer".

Then add the exports to bashrc:

```bash
echo 'export PATH=/usr/local/cuda-13.0/bin:$PATH' >> ~/.bashrc
echo 'export LD_LIBRARY_PATH=/usr/local/cuda-13.0/lib64:$LD_LIBRARY_PATH' >> ~/.bashrc
```

### 4. Verify CUDA installation

Check CUDA version:

```bash
nvcc --version
```

You should see output like:

```
Cuda compilation tools, release 13.x, V13.x.x
```

---

## Verify CUDA with PyTorch

You can test CUDA and PyTorch integration using this simple script:

```python
import torch

print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("GPU name:", torch.cuda.get_device_name(0))
```
Expected output (if everything is working):

```
CUDA available: True
GPU name: NVIDIA GeForce RTX XXXX
```

---

## ✅ Summary

| Step | Description |
|------|--------------|
| 1 | Install Python and virtual environment |
| 2 | Install PyTorch |
| 3 | Verify NVIDIA drivers |
| 4 | Install CUDA Toolkit |
| 5 | Test CUDA availability in PyTorch |

---

**Author:** Wael  
**Tested on:** Ubuntu 24.04 LTS  
