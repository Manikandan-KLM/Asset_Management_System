# Asset Management System

## Project Description

This is a FastAPI-based Asset Management System with JWT Authentication and Role-Based Authorization.

## Features

- User Registration
- User Login
- JWT Authentication
- Asset Management (CRUD)
- Asset Allocation
- Search Assets
- Filter Assets
- Pagination
- Soft Delete
- Admin & Employee Roles

## Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Uvicorn

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
```

### 2. Go to Project Folder

```bash
cd Asset_Management_System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Run the Server

```bash
uvicorn main:app --reload
```

## Swagger Documentation

Open your browser:

http://127.0.0.1:8000/docs

## API Endpoints

### Authentication

- POST /auth/register
- POST /auth/login

### Assets

- POST /assets
- GET /assets
- GET /assets/{id}
- PUT /assets/{id}
- DELETE /assets/{id}

### Allocations

- POST /allocations
- GET /allocations
- GET /allocations/{id}
- PUT /allocations/{id}

## Roles

### Admin

- Manage Assets
- Manage Allocations

### Employee

- View Assigned Assets

## Author

ManiKandan