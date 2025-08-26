#!/bin/bash
echo "Starting Weather Journal App..."
docker run -d --name db --network weather_net -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=weather_db -v weather_data:/var/lib/postgresql/data --restart unless-stopped postgres:15
docker run -d --name web --network weather_net -p 5000:5000 -e DB_HOST=db -e DB_NAME=weather_db -e DB_USER=postgres -e DB_PASS=postgres --restart unless-stopped weather-web
echo "The app is available at http://localhost:5000"

