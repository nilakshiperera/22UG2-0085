#!/bin/bash
echo "Building Docker images and creating volumes..."
docker network create weather_net 2>/dev/null || true
docker volume create weather_data 2>/dev/null || true
docker build -t weather-web ./app
echo "Preparation done."

