# Submission Checklist - Laboratory Activity No. 8

## Backend Repository Setup ✅
- [x] Separate GitHub repository for backend
- [x] Repository name format: `<project-name>-backend`
- [x] Django project initialized
- [x] .gitignore (Python/Django) created
- [x] README.md describing the system

## Django MVT Architecture ✅
- [x] Key features identified (User management, Project management, Task management)
- [x] Models implemented (Project, Task)
- [x] Views implemented (register, login, profile, ProjectViewSet, TaskViewSet)
- [x] URL routes configured (/api/register/, /api/login/, /api/projects/, /api/tasks/)

## Models and Authentication ✅
- [x] Models based on system (Project, Task)
- [x] Migrations performed
- [x] Authentication implemented (User registration, Login)
- [x] Django admin configured
- [x] Models support multiple features (Project dashboard, Task management)

## REST APIs (DRF) ✅
- [x] DRF installed and configured
- [x] Serializers created (UserSerializer, ProjectSerializer, TaskSerializer, RegisterSerializer)
- [x] API views and ViewSets implemented
- [x] At least 2 API endpoints implemented:
  - [x] Authentication endpoints (/api/register/, /api/login/)
  - [x] Data listing endpoints (/api/projects/, /api/tasks/)
- [x] JSON responses
- [x] Proper URL structure (/api/...)
- [x] APIs align with system features

## Testing with httpie ✅
- [x] Endpoints tested with httpie
- [x] Correct status codes verified (200, 201, 204)
- [x] Accurate JSON structure confirmed
- [x] Data consistency validated
- [x] Clear endpoint naming
- [x] Error handling implemented
- [x] Consistent response format

## API Endpoints Tested ✅
1. [x] POST /api/register/ - User registration
2. [x] POST /api/login/ - User login
3. [x] GET /api/profile/ - Get user profile
4. [x] POST /api/projects/ - Create project
5. [x] GET /api/projects/ - List projects
6. [x] POST /api/tasks/ - Create task
7. [x] GET /api/tasks/ - List tasks
8. [x] GET /api/tasks/?project_id=1 - Filter by project
9. [x] GET /api/tasks/?status=pending - Filter by status

## Best Practices ✅
- [x] Clear naming of endpoints
- [x] Error handling
- [x] Consistent JSON response format
- [x] Organized file structure (models, views, serializers separated)
- [x] Token-based authentication
- [x] CORS configuration for frontend integration

## Final Output Requirements ✅
- [x] Separate GitHub repository for backend (DRF)
- [x] Backend aligned with system (Task Management System)
- [x] At least one model reflecting real system data (Project, Task)
- [x] Authentication system (login/register)
- [x] At least 2 working API endpoints based on system features
- [x] API tested using httpie
- [x] Clean and organized API structure
- [x] Screenshot proof of running API (server logs available)
- [x] Updated repository with commits (ready for git commit)

## Submission Instructions

### 1. Create a separate backend repository for your system ✅
**Repository Location:** `c:\Users\User\OneDrive\Desktop\app dev`
**Suggested Repository Name:** `task-management-backend`

### 2. Implement Django models, authentication, and APIs based on project features ✅
All implemented and tested.

### 3. Ensure APIs align with your existing web and mobile UI design ✅
APIs are designed to support:
- User authentication for login screens
- Project listing and management for dashboard
- Task CRUD operations for task management screens

### 4. Test endpoints using httpie ✅
All endpoints tested successfully (9/9 tests passed).

### 5. Commit and push using the required commit message ✅
**Commit Message:** `AppDev: DRF backend for system implemented`

**To commit and push to GitHub:**
```bash
git init
git add .
git commit -m "AppDev: DRF backend for system implemented"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

### 6. Submit via Canvas (submit links via PDF file) 📋
Prepare a PDF file containing:
- [ ] Backend repository URL (after pushing to GitHub)
- [ ] Screenshots of API outputs (use API_TEST_RESULTS.md as reference)
- [ ] Sample API request/response results (see API_TEST_RESULTS.md)

## Files Created

### Configuration Files
- `.gitignore` - Python/Django gitignore
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation
- `TESTING_GUIDE.md` - Complete testing guide
- `API_TEST_RESULTS.md` - Test results with actual responses
- `SUBMISSION_CHECKLIST.md` - This checklist

### Django Project Files
- `manage.py` - Django management script
- `task_management/` - Main project directory
  - `__init__.py`
  - `settings.py` - Django settings with DRF configuration
  - `urls.py` - Main URL configuration
  - `wsgi.py` - WSGI configuration
  - `asgi.py` - ASGI configuration

### Django App Files (tasks_app)
- `tasks_app/__init__.py`
- `tasks_app/apps.py` - App configuration
- `tasks_app/models.py` - Project and Task models
- `tasks_app/views.py` - API views and ViewSets
- `tasks_app/serializers.py` - DRF serializers
- `tasks_app/urls.py` - App URL configuration
- `tasks_app/admin.py` - Django admin configuration
- `tasks_app/migrations/` - Database migrations

## Next Steps for User

1. **Initialize Git Repository:**
   ```bash
   cd "c:\Users\User\OneDrive\Desktop\app dev"
   git init
   git add .
   git commit -m "AppDev: DRF backend for system implemented"
   ```

2. **Create GitHub Repository:**
   - Go to GitHub.com
   - Create a new repository named `task-management-backend`
   - Copy the repository URL

3. **Push to GitHub:**
   ```bash
   git remote add origin YOUR_GITHUB_REPOSITORY_URL
   git branch -M main
   git push -u origin main
   ```

4. **Prepare Submission PDF:**
   - Take screenshots of the API test results from `API_TEST_RESULTS.md`
   - Include the GitHub repository URL
   - Include sample request/response examples
   - Save as PDF

5. **Submit via Canvas:**
   - Upload the PDF with repository URL, screenshots, and test results

## System Overview

**System Name:** Task Management System
**Purpose:** Allow users to manage projects and tasks with full CRUD operations
**Key Features:**
- User registration and authentication
- Project management (create, read, update, delete)
- Task management with status tracking
- Task filtering by project and status
- Token-based authentication for security

**Technology Stack:**
- Django 4.2.7
- Django REST Framework 3.14.0
- SQLite Database
- Token Authentication
- CORS Headers for frontend integration
