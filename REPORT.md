# NIMBUSCART
## Containerized Full-Stack Product Management Application

---

# PROJECT REPORT

## 1. Abstract

NimbusCart is a full-stack product management web application designed to demonstrate the development, containerization, and deployment of a simple product catalog system.

The application allows users to add, view, update, and delete products while maintaining product information such as name, price, and stock quantity.

The frontend is developed using HTML, CSS, and JavaScript and is served through an Nginx web server. The backend is implemented using Python Flask and exposes RESTful API endpoints for product management. MySQL is used as the relational database for storing product information.

Docker and Docker Compose are used to containerize and orchestrate the frontend, backend, and database services. Nginx is configured as a reverse proxy to forward API requests from the frontend to the Flask backend.

The project also uses a persistent Docker volume for MySQL so that product data remains available even after containers are stopped and recreated.

---

# 2. Introduction

Modern web applications commonly use multiple independent components such as frontend interfaces, backend APIs, and databases. Managing these components individually can make application deployment and configuration more difficult.

NimbusCart demonstrates a simple but complete full-stack architecture in which the frontend, backend, and database are separated into different services.

The project combines:

- HTML, CSS, and JavaScript for the frontend
- Nginx for serving the frontend and reverse proxying API requests
- Flask for the backend REST API
- MySQL for persistent data storage
- Docker for containerization
- Docker Compose for multi-container orchestration

The project provides practical experience with application development, REST APIs, database connectivity, containerization, networking, service communication, and persistent storage.

---

# 3. Problem Statement

Managing product information requires a system that can efficiently store and manipulate product data.

A basic product management system should allow users to:

1. Add products
2. View available products
3. Update product information
4. Delete products
5. Maintain product data reliably

Additionally, deploying the application should be simple and reproducible across different environments.

NimbusCart addresses these requirements by combining a REST-based backend with a database-driven frontend and containerizing the complete application using Docker.

---

# 4. Objectives

The main objectives of NimbusCart are:

- To develop a simple full-stack product management application.
- To implement CRUD operations using a REST API.
- To connect a Flask backend with a MySQL database.
- To create a simple and responsive frontend interface.
- To containerize the application using Docker.
- To orchestrate multiple services using Docker Compose.
- To configure Nginx as a reverse proxy.
- To implement persistent MySQL storage using Docker volumes.
- To implement database health checking.
- To demonstrate communication between independent application services.

---

# 5. Scope of the Project

The current scope of NimbusCart includes:

- Product creation
- Product retrieval
- Product modification
- Product deletion
- Product price management
- Product stock management
- REST API communication
- MySQL database storage
- Docker-based deployment
- Nginx reverse proxy
- Persistent database storage

The application is designed as a foundation that can be extended into a larger e-commerce management platform.

---

# 6. Technologies Used

## 6.1 Frontend

- HTML5
- CSS3
- JavaScript

The frontend provides the user interface for interacting with products and communicates with the backend through HTTP requests.

## 6.2 Backend

- Python
- Flask
- Flask-CORS
- MySQL Connector/Python

Flask provides the REST API used for product management and communication with the MySQL database.

## 6.3 Database

- MySQL 8.0

MySQL stores product information in a relational database.

## 6.4 Web Server

- Nginx

Nginx serves the frontend application and forwards `/api` requests to the Flask backend.

## 6.5 Containerization

- Docker
- Docker Compose

Docker is used to create isolated application containers while Docker Compose manages the complete multi-service application.

## 6.6 Development Environment

- Ubuntu on WSL2
- Visual Studio Code / Terminal
- Git and GitHub

---

# 7. System Architecture

The NimbusCart application follows a multi-container architecture.

```text
                       USER
                         |
                         v
                +----------------+
                |     NGINX      |
                |    Frontend    |
                |    Port 8080   |
                +-------+--------+
                        |
                     /api/*
                        |
                        v
                +----------------+
                |     FLASK      |
                |   REST API     |
                |    Port 5000   |
                +-------+--------+
                        |
                        v
                +----------------+
                |     MYSQL      |
                |   Database     |
                |    Port 3306   |
                +-------+--------+
                        |
                        v
                +----------------+
                | Docker Volume  |
                | mysql_data     |
                +----------------+
