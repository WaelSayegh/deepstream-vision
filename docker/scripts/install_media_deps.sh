#!/usr/bin/env bash
set -euo pipefail

# Run DeepStream's optional additional install script
if [[ -x "/opt/nvidia/deepstream/deepstream/user_additional_install.sh" ]]; then
	/opt/nvidia/deepstream/deepstream/user_additional_install.sh
fi

apt-get update
apt-get clean
rm -rf /var/lib/apt/lists/*
