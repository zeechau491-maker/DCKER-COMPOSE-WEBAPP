## Multi Container App with Docker Compose 


A production style multi container application  built with docker compose.
Runs three containers simultaneously,

a pyython flask app a postgre sql database and an nginx reverse proxy
all spun up with a single command 

## What it does 

runs a python flask web application 

connects to a postgre sql database container 

sits behind an Nginx reverse proxy on port 80 

all these three services start with one command (docker-compose up -d)

uses .env file for credentials-never hardcoded

Data persists across container restarts via docker volumes 
