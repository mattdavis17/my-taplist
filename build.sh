#!/bin/bash

set -e

# Default values
TAG="my-taplist:latest"
BUILD_ARGS=()
NO_CACHE=""
ENV_FILE=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --build-arg)
      BUILD_ARGS+=("--build-arg" "$2")
      shift 2
      ;;
    --env-file)
      ENV_FILE="$2"
      shift 2
      ;;
    --tag)
      TAG="$2"
      shift 2
      ;;
    --no-cache)
      NO_CACHE="--no-cache"
      shift
      ;;
    *)
      shift
      ;;
  esac
done

# Build the Docker image
docker build $NO_CACHE "${BUILD_ARGS[@]}" -t "$TAG" -f Dockerfile .

# Run the Docker image
if [[ -n "$ENV_FILE" ]]; then
  docker run --env-file "$ENV_FILE" "$TAG"
else
  docker run "$TAG"
fi