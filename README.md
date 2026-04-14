# Task Management System - Backend API

## Overview
This is the backend API for a Task Management System built with Django REST Framework (DRF). The system allows users to manage tasks and projects with full CRUD operations and authentication.

## System Features
- User registration and authentication
- Project management
- Task management with status tracking
- RESTful API endpoints
- JWT-based authentication

## Technology Stack
- Django 4.2
- Django REST Framework 3.14
- Python 3.10+

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser:
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/register/` - Register a new user
- `POST /api/login/` - Login and get token

### Projects
- `GET /api/projects/` - List all projects
- `POST /api/projects/` - Create a new project
- `GET /api/projects/{id}/` - Retrieve a project
- `PUT /api/projects/{id}/` - Update a project
- `DELETE /api/projects/{id}/` - Delete a project

### Tasks
- `GET /api/tasks/` - List all tasks
- `POST /api/tasks/` - Create a new task
- `GET /api/tasks/{id}/` - Retrieve a task
- `PUT /api/tasks/{id}/` - Update a task
- `DELETE /api/tasks/{id}/` - Delete a task

## Testing with httpie

### Register a user:
```bash
http POST http://127.0.0.1:8000/api/register/ username="testuser" password="testpass123" email="test@example.com"
```

### Login:
```bash
http POST http://127.0.0.1:8000/api/login/ username="testuser" password="testpass123"
```

### Get projects (requires token):
```bash
http GET http://127.0.0.1:8000/api/projects/ "Authorization: Token YOUR_TOKEN_HERE"
```

### Create a project:
```bash
http POST http://127.0.0.1:8000/api/projects/ name="My Project" description="Project description" "Authorization: Token YOUR_TOKEN_HERE"
```

### Get tasks:
```bash
http GET http://127.0.0.1:8000/api/tasks/ "Authorization: Token YOUR_TOKEN_HERE"
```

### Create a task:
```bash
http POST http://127.0.0.1:8000/api/tasks/ title="Complete task" description="Task description" status="pending" project_id=1 "Authorization: Token YOUR_TOKEN_HERE"
```

## Models

### User
Extended Django user model with email field

### Project
- name: CharField
- description: TextField
- owner: ForeignKey to User
- created_at: DateTimeField
- updated_at: DateTimeField

### Task
- title: CharField
- description: TextField
- status: ChoiceField (pending, in_progress, completed)
- priority: ChoiceField (low, medium, high)
- project: ForeignKey to Project
- assigned_to: ForeignKey to User
- created_at: DateTimeField
- updated_at: DateTimeField

## Django Admin
Access the admin panel at http://127.0.0.1:8000/admin/ to manage users, projects, and tasks.
