# Django Task Management API

A RESTful API for task management with user authentication, Celery background tasks, and Django signals.

## Features

- User registration and JWT authentication
- CRUD operations for tasks
- Task filtering by status
- Celery background tasks for notifications
- Django signals for task completion events
- PostgreSQL database
- Redis message broker

## Requirements

- Python 3.8+
- PostgreSQL
- Redis

## Installation

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database and Redis credentials
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

## Running the Application

1. Start Redis:
   ```bash
   redis-server --port 6380
   ```

2. Start Celery worker:
   ```bash
   celery -A taskmanager worker -l info --pool=solo
   ```

3. Start Django server:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

- `POST /api/register/` - User registration
- `POST /api/login/` - User login
- `GET /api/tasks/` - List tasks (with filtering)
- `POST /api/tasks/` - Create task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task
- `DELETE /api/tasks/{id}/` - Delete task
- `PATCH /api/tasks/{id}/mark-completed/` - Mark task as completed

## Usage Examples

### Register User
```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password123"}'
```

### Create Task
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"title": "Complete assignment", "description": "Finish Django project", "due_date": "2026-04-10T18:00:00", "status": "pending"}'
```

### List Tasks
```bash
curl -X GET http://127.0.0.1:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Filter Tasks by Status
```bash
curl -X GET http://127.0.0.1:8000/api/tasks/?status=pending \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Mark Task as Completed
```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/1/mark-completed/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Technology Stack

- Django 6.0.3
- Django REST Framework
- Celery
- Redis
- PostgreSQL
- JWT Authentication (djangorestframework-simplejwt)
- Django Filters

## Project Structure

```
django_assignment/
├── taskmanager/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── celery.py
│   └── wsgi.py
├── tasks/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   ├── signals.py
│   └── tasks.py
├── venv/
├── .env
├── .env.example
├── requirements.txt
└── README.md
```

## Database Schema

### Task Model
- `user` (ForeignKey to User)
- `title` (CharField, max_length=200)
- `description` (TextField, blank=True)
- `due_date` (DateTimeField, with validation for future dates)
- `status` (CharField, choices: 'pending', 'completed')
- `created_at` (DateTimeField, auto_now_add=True)
- `updated_at` (DateTimeField, auto_now=True)

## Background Tasks

### Celery Tasks
1. **Task Creation Notification**: Triggered when a new task is created
2. **Task Completion Notification**: Triggered when a task is marked as completed

### Django Signals
- **post_save signal** on Task model to log task completion events

## Environment Variables

Create a `.env` file with the following variables:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=taskmanager_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
REDIS_URL=redis://localhost:6380/0
```

## API Testing

The API can be tested using:
- Django REST Framework browsable API (http://127.0.0.1:8000/api/)
- Postman collection
- curl commands
- Any HTTP client

## Features Implemented

✅ User registration and authentication with JWT
✅ Task CRUD operations
✅ Task filtering by status
✅ User task isolation (users can only access their own tasks)
✅ Celery background tasks for notifications
✅ Django signals for event-driven actions
✅ PostgreSQL integration
✅ Redis message broker
✅ Input validation and error handling
✅ RESTful API design
✅ Comprehensive documentation

## Author

Django Task Management API - Assignment Project
