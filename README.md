# Web in a Box

Author: Luisa Avila Ramos
Course: IT 3200 - Cloud Computing

This project is a simple Flask web application
that displays student information and provides
JSON output. The application uses Docker and
is deployed on AWS EC2.

## Build and Run

docker build -t student-app .

docker run -d -p 3001:3000 --name student-app student-app

## Endpoints

/ - Student information webpage
/api - JSON output
