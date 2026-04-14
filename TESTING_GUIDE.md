# API Testing Guide

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

4. Run the development server:
```bash
python manage.py runserver
```

5. Install httpie (if not already installed):
```bash
pip install httpie
```

## API Testing Commands

### 1. Register a New User
```bash
http POST http://127.0.0.1:8000/api/register/ username="testuser" password="TestPass123!" email="test@example.com"
```

**Expected Response (201 Created):**
```json
{
    "user": {
        "id": 1,
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "",
        "last_name": ""
    },
    "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

### 2. Login
```bash
http POST http://127.0.0.1:8000/api/login/ username="testuser" password="TestPass123!"
```

**Expected Response (200 OK):**
```json
{
    "user": {
        "id": 1,
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "",
        "last_name": ""
    },
    "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

### 3. Get User Profile (Requires Token)
Replace `YOUR_TOKEN` with the token from registration/login.
```bash
http GET http://127.0.0.1:8000/api/profile/ "Authorization: Token YOUR_TOKEN"
```

**Expected Response (200 OK):**
```json
{
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "first_name": "",
    "last_name": ""
}
```

### 4. Create a Project (Requires Token)
```bash
http POST http://127.0.0.1:8000/api/projects/ name="My First Project" description="This is a test project" "Authorization: Token YOUR_TOKEN"
```

**Expected Response (201 Created):**
```json
{
    "id": 1,
    "name": "My First Project",
    "description": "This is a test project",
    "owner": {
        "id": 1,
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "",
        "last_name": ""
    },
    "status": "active",
    "tasks_count": 0,
    "created_at": "2024-01-15T10:30:00.000000Z",
    "updated_at": "2024-01-15T10:30:00.000000Z"
}
```

### 5. List All Projects (Requires Token)
```bash
http GET http://127.0.0.1:8000/api/projects/ "Authorization: Token YOUR_TOKEN"
```

**Expected Response (200 OK):**
```json
[
    {
        "id": 1,
        "name": "My First Project",
        "description": "This is a test project",
        "owner": {
            "id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "first_name": "",
            "last_name": ""
        },
        "status": "active",
        "tasks_count": 0,
        "created_at": "2024-01-15T10:30:00.000000Z",
        "updated_at": "2024-01-15T10:30:00.000000Z"
    }
]
```

### 6. Get a Specific Project (Requires Token)
```bash
http GET http://127.0.0.1:8000/api/projects/1/ "Authorization: Token YOUR_TOKEN"
```

### 7. Update a Project (Requires Token)
```bash
http PUT http://127.0.0.1:8000/api/projects/1/ name="Updated Project Name" description="Updated description" "Authorization: Token YOUR_TOKEN"
```

### 8. Create a Task (Requires Token)
Replace `1` with the actual project ID.
```bash
http POST http://127.0.0.1:8000/api/tasks/ title="Complete API Documentation" description="Write comprehensive API documentation" status="pending" priority="high" project_id:=1 "Authorization: Token YOUR_TOKEN"
```

**Expected Response (201 Created):**
```json
{
    "id": 1,
    "title": "Complete API Documentation",
    "description": "Write comprehensive API documentation",
    "status": "pending",
    "priority": "high",
    "project": {
        "id": 1,
        "name": "My First Project",
        "description": "This is a test project",
        "owner": {
            "id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "first_name": "",
            "last_name": ""
        },
        "status": "active",
        "tasks_count": 1,
        "created_at": "2024-01-15T10:30:00.000000Z",
        "updated_at": "2024-01-15T10:30:00.000000Z"
    },
    "assigned_to": null,
    "due_date": null,
    "created_at": "2024-01-15T10:35:00.000000Z",
    "updated_at": "2024-01-15T10:35:00.000000Z"
}
```

### 9. List All Tasks (Requires Token)
```bash
http GET http://127.0.0.1:8000/api/tasks/ "Authorization: Token YOUR_TOKEN"
```

### 10. Filter Tasks by Project (Requires Token)
```bash
http GET http://127.0.0.1:8000/api/tasks/?project_id=1 "Authorization: Token YOUR_TOKEN"
```

### 11. Filter Tasks by Status (Requires Token)
```bash
http GET http://127.0.0.1:8000/api/tasks/?status=pending "Authorization: Token YOUR_TOKEN"
```

### 12. Update a Task (Requires Token)
```bash
http PUT http://127.0.0.1:8000/api/tasks/1/ title="Updated Task Title" status="in_progress" project_id:=1 "Authorization: Token YOUR_TOKEN"
```

### 13. Delete a Task (Requires Token)
```bash
http DELETE http://127.0.0.1:8000/api/tasks/1/ "Authorization: Token YOUR_TOKEN"
```

**Expected Response (204 No Content)**

### 14. Delete a Project (Requires Token)
```bash
http DELETE http://127.0.0.1:8000/api/projects/1/ "Authorization: Token YOUR_TOKEN"
```

**Expected Response (204 No Content)**

## Error Handling Examples

### Invalid Login Credentials
```bash
http POST http://127.0.0.1:8000/api/login/ username="wronguser" password="wrongpass"
```

**Expected Response (401 Unauthorized):**
```json
{
    "error": "Invalid credentials"
}
```

### Missing Token
```bash
http GET http://127.0.0.1:8000/api/projects/
```

**Expected Response (401 Unauthorized):**
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### Invalid Project ID
```bash
http POST http://127.0.0.1:8000/api/tasks/ title="Test Task" project_id:=999 "Authorization: Token YOUR_TOKEN"
```

**Expected Response (400 Bad Request):**
```json
{
    "project_id": ["Project not found"]
}
```

## Django Admin Access

1. Go to: http://127.0.0.1:8000/admin/
2. Login with your superuser credentials
3. Manage Users, Projects, and Tasks through the admin interface

## Submission Checklist

- [ ] All API endpoints tested with httpie
- [ ] Screenshots of API responses captured
- [ ] Repository committed with message: "AppDev: DRF backend for system implemented"
- [ ] Repository pushed to GitHub
- [ ] Backend repository URL ready for submission
- [ ] API output screenshots ready for submission
- [ ] Sample request/response results documented
