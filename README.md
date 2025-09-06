# TaskFlow API 🚀

A modern, scalable Task Management API built with FastAPI following Single Responsibility Principle (SRP). This personal project demonstrates clean architecture patterns and RESTful API design.

## ✨ Features

- 🔐 **JWT Authentication** - Secure user registration and login
- 📝 **Task Management** - Complete CRUD operations for tasks
- 🏷️ **Category System** - Organize tasks by categories
- ✅ **Status Tracking** - Mark tasks as completed or pending
- 🔍 **Smart Filtering** - Filter tasks by status, category, or custom queries
- 📊 **User-specific Data** - Each user manages their own tasks
- 📚 **Interactive Documentation** - Auto-generated API docs with Swagger UI

## 🛠️ Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and Object-Relational Mapping (ORM)
- **SQLite** - Lightweight, file-based database
- **Pydantic** - Data validation using Python type annotations
- **JWT** - JSON Web Tokens for authentication
- **Bcrypt** - Password hashing
- **Uvicorn** - Lightning-fast ASGI server

## 📁 Project Structure

```
task_manager/
├── README.md
├── requirements.txt
├── task_manager.db          # SQLite database (auto-generated)
└── app/
    ├── __init__.py
    ├── main.py              # FastAPI application entry point
    ├── database.py          # Database configuration and connection
    ├── models/              # SQLAlchemy database models
    │   ├── __init__.py
    │   ├── user.py          # User model
    │   └── task.py          # Task model
    ├── schemas/             # Pydantic schemas for data validation
    │   ├── __init__.py
    │   ├── user.py          # User-related schemas
    │   └── task.py          # Task-related schemas
    ├── repositories/        # Data access layer
    │   ├── __init__.py
    │   ├── user_repo.py     # User database operations
    │   └── task_repo.py     # Task database operations
    ├── services/            # Business logic layer
    │   ├── __init__.py
    │   ├── auth_service.py  # Authentication logic
    │   └── task_service.py  # Task business logic
    └── routers/             # API route handlers
        ├── __init__.py
        ├── auth.py          # Authentication endpoints
        └── tasks.py         # Task management endpoints
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/taskflow-api.git
   cd taskflow-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Access the API**
   - **API Documentation:** http://localhost:8000/docs
   - **Alternative Docs:** http://localhost:8000/redoc
   - **Base URL:** http://localhost:8000

## 📖 API Documentation

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/token` | Login and get access token |
| GET | `/auth/me` | Get current user information |

### Task Management Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks/` | Get all user tasks with optional filters |
| POST | `/tasks/` | Create a new task |
| GET | `/tasks/{task_id}` | Get specific task by ID |
| PUT | `/tasks/{task_id}` | Update an existing task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Query Parameters

**For GET `/tasks/`:**
- `status` - Filter by task status (`completed`, `pending`)
- `category` - Filter by task category (e.g., `work`, `personal`)
- `skip` - Number of tasks to skip (pagination)
- `limit` - Maximum number of tasks to return (pagination)

## 🧪 API Usage Examples

### 1. Register a New User

```bash
curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "johndoe",
       "email": "john@example.com",
       "password": "secretpassword"
     }'
```

### 2. Login and Get Token

```bash
curl -X POST "http://localhost:8000/auth/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=johndoe&password=secretpassword"
```

### 3. Create a Task

```bash
curl -X POST "http://localhost:8000/tasks/" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Complete project documentation",
       "description": "Write comprehensive README and API docs",
       "category": "work"
     }'
```

### 4. Get All Tasks

```bash
curl -X GET "http://localhost:8000/tasks/" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Filter Tasks by Status

```bash
# Get completed tasks
curl -X GET "http://localhost:8000/tasks/?status=completed" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get pending tasks
curl -X GET "http://localhost:8000/tasks/?status=pending" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🏗️ Architecture

This project follows the **Single Responsibility Principle (SRP)** with a clean layered architecture:

### Layers

1. **Models Layer** - Database table definitions using SQLAlchemy ORM
2. **Schemas Layer** - Data validation and serialization using Pydantic
3. **Repository Layer** - Data access operations and database queries
4. **Service Layer** - Business logic and application rules
5. **Router Layer** - HTTP request handling and response formatting

### Design Patterns

- **Repository Pattern** - Abstracts data access logic
- **Service Pattern** - Encapsulates business logic
- **Dependency Injection** - Used throughout FastAPI for database sessions and user authentication

## 🗄️ Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - Unique email address
- `hashed_password` - Bcrypt hashed password
- `is_active` - Account status

### Tasks Table
- `id` - Primary key
- `title` - Task title
- `description` - Task description
- `is_completed` - Completion status
- `category` - Task category
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp
- `owner_id` - Foreign key to users table

## 🔧 Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
SECRET_KEY=your-super-secret-jwt-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./task_manager.db
```

### Security Configuration

- JWT tokens expire in 30 minutes by default
- Passwords are hashed using bcrypt
- All task operations require authentication

## 🧪 Testing

### Using the Interactive Docs

1. Go to http://localhost:8000/docs
2. Click "Try it out" on any endpoint
3. Fill in the required parameters
4. Click "Execute" to test the API

### Using curl (Command Line)

See the API Usage Examples section above for detailed curl commands.

## 🚀 Deployment

### Local Development
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker (Optional)

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 To-Do / Future Enhancements

- [ ] Add task priority levels
- [ ] Implement task due dates and reminders
- [ ] Add task sharing between users
- [ ] Implement real-time notifications
- [ ] Add task analytics and reporting
- [ ] Integrate with external calendar systems
- [ ] Add file attachments to tasks
- [ ] Implement task templates

## 🐛 Known Issues

- None currently reported

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

## 🙏 Acknowledgments

- FastAPI for the amazing web framework
- SQLAlchemy team for the excellent ORM
- Pydantic for data validation
- The Python community for continuous inspiration

---

⭐ **Star this repository if you found it helpful!**

📧 **Questions?** Feel free to reach out or create an issue.

🚀 **Happy Coding!**