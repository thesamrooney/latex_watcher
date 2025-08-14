#!/bin/bash

# Exit on error
set -e

# Image name and tag
IMAGE_NAME="my-latex-watcher"
IMAGE_TAG="latest"

# Build the Docker image
echo "Building Docker image: $IMAGE_NAME:$IMAGE_TAG"
docker build -t "$IMAGE_NAME:$IMAGE_TAG" .

echo "Successfully built $IMAGE_NAME:$IMAGE_TAG"