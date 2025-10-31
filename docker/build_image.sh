#!/bin/bash

DOCKER_BUILDKIT=1 docker build \
  --network host \
  -t deepstream_inmind:latest  \
  -f docker/Dockerfile $@ .