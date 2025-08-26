# 🌦 Weather Journal Application

## **Application Description**

The Weather Journal is a web application that allows users to search and view real-time weather information for any city. The application also stores weather history in a PostgreSQL database, so data remains persistent even after restarting containers.


##  **Deployment Requirements**
Before running the application, ensure you have the following installed:

* Docker (>= 20.10)
* Docker Compose (>= 2.0)
* Git (for cloning repository)


## **Network and Volume Details**

* Network: A Docker bridge network is created for communication between the Flask app and PostgreSQL database.
* Volume: A named volume is used to persist PostgreSQL data, ensuring that weather history remains intact even if containers are stopped/restarted.


##  **Container Configuration**

### 1. Flask App Container
* Runs the weather journal application.
* Exposes port 5000 to the host machine.

### 2. PostgreSQL Container
* Stores weather history.
* Uses named volume for persistent data.
* Runs on port 5432 (database connection)


## **Container List**

| Container Name | Role                  | Port Mapping | Volume                                  |
| -------------- | --------------------- | ------------ | --------------------------------------- |
| `weather-app`  | Flask web application | `5000:5000`  |  `weather_data`                         |
| `weather-db`   | PostgreSQL database   | `5432`       | `weather_data:/var/lib/postgresql/data` |


## **Instructions**

### 1.Prepare Application Resources
./prepare-app.sh

Output:
* Preparing app ...

### 2.Run the Application
./start-app.sh

Output:
* Running app ...
* The app is available at http://localhost:5000

### 3.Access the Application
* Open a web browser
* Visit: http://localhost:5000

### 4.Pause the Application
./stop-app.sh

Output:
* Stopping app ...

### 5. Delete All Application Resources
./remove-app.sh

Output:
* Removed app.


## **Example Workflow**
*#Create application resources*
./prepare-app.sh

* Preparing app ...

*#Run the application*
./start-app.sh

* Running app ...

* The app is available at http://localhost:5000

*#Open a web browser and interact with the application*

*#Pause the application*
./stop-app.sh

* Stopping app ...

*#Delete all application resources*
./remove-app.sh

* Removed app.

## **Application Interface**
<img width="1211" height="657" alt="Screenshot 2025-08-26 032802" src="https://github.com/user-attachments/assets/412df6d8-22eb-4858-9b7e-cf97a3f4710e" />




