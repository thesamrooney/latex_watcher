#!/bin/bash

# Exit on error
set -e

# Path to the Git repository containing docker-compose.yaml
REPO_DIR="$HOME/git/latex_watcher"

# Check if docker-compose.yaml exists in the repo
if [ ! -f "$REPO_DIR/docker-compose.yaml" ]; then
    echo "Error: docker-compose.yaml not found in $REPO_DIR"
    exit 1
fi

# Check if docker compose is installed
if ! command -v docker &> /dev/null || ! docker compose version &> /dev/null; then
    echo "Error: Docker Compose V2 (docker compose) is not installed. Please install Docker and ensure the 'compose' subcommand is available."
    exit 1
fi

# Run docker compose with the config from REPO_DIR, mapping current directory to /workspace
echo "Starting LaTeX watcher in $(pwd)"
sudo docker compose -f "$REPO_DIR/docker-compose.yaml" up
