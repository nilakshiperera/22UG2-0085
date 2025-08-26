#!/bin/bash
echo "Removing all resources..."
docker rm -f web db
docker rmi weather-web
docker volume rm weather_data
docker network rm weather_net
echo "Removed app."

