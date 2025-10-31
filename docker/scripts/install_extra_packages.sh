#!/usr/bin/env bash
set -euo pipefail

# Install extra packages
apt-get update && apt-get install -y mesa-utils

# TODO: See if needed.
# apt-get install --reinstall libflac8 libmp3lame0 libxvidcore4 ffmpeg

# Clean up
apt-get clean
rm -rf /var/lib/apt/lists/*
