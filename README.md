# NimbusCart

NimbusCart is a containerized full-stack product management application built using Flask, MySQL, JavaScript, HTML/CSS, Docker, Docker Compose, and Nginx.

The application provides a simple product catalog where users can add, view, update, and delete products. The complete application is deployed as multiple Docker services and uses Nginx as a reverse proxy between the frontend and backend.

## Features

- Add new products
- View all products
- Update existing products
- Delete products
- Product price and stock management
- RESTful Flask API
- MySQL database integration
- Persistent database storage using Docker volumes
- Dockerized frontend, backend, and database
- Docker Compose orchestration
- Nginx reverse proxy
- MySQL health check
- Responsive frontend interface
- Environment-based database configuration

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Nginx

### Backend
- Python
- Flask
- Flask-CORS
- MySQL Connector/Python

### Database
- MySQL 8.0

### DevOps / Deployment
- Docker
- Docker Compose
- Nginx
- WSL2 / Ubuntu

## System Architecture

```text
                    Browser
                       |
                       v
              Nginx Frontend
                Port 8080
                       |
                  /api requests
                       |
                       v
                Flask REST API
                  Port 5000
                       |
                       v
                 MySQL Database
                   Port 3306
                       |
                       v
              Docker Persistent
                    Volume
