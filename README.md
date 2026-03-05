# Task Manager API

A REST API built with **FastAPI** and **SQLAlchemy ORM**, featuring JWT authentication, role-based access control, and full task management.

---

## Features

- User registration and login
- JWT access tokens + refresh tokens
- Role-based authorization (admin / user)
- Full CRUD for tasks
- SQLite database via SQLAlchemy ORM
- Auto-generated Swagger UI docs

---

## Project Structure

```
app/
├── api/
│   └── routes.py          # All API endpoints
├── core/
│   └── config.py          # App config (optional)
├── dependencies/
│   ├── auth.py            # Auth dependencies
│   └── database.py        # DB session & engine
├── models/
│   ├── user_model.py      # User ORM model
│   └── task_model.py      # Task ORM model
├── schemas/
│   ├── user_schema.py     # Pydantic schemas for users
│   └── task.py            # Pydantic schemas for tasks
├── services/
│   ├── user_service.py    # User business logic
│   └── task_service.py    # Task business logic
├── utils/
│   └── security.py        # JWT & password hashing
└── main.py                # App entry point
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file
Create a file named `.env` in the root folder with:
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./tasks.db
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```
> ⚠️ Never share or push your `.env` file to GitHub.

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

### 6. Open Swagger UI
```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register` | Register a new user |
| POST | `/login` | Login and get tokens |
| POST | `/refresh` | Get new access token using refresh token |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| POST | `/tasks` | Create a new task |
| GET | `/tasks/{id}` | Get task by ID |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

### Protected
| Method | Endpoint | Description | Role |
|--------|----------|-------------|------|
| GET | `/protected` | Test protected route | any logged-in user |
| DELETE | `/delete-user` | Delete user | admin only |

---

## Testing with Swagger UI

1. **Register** — `POST /register` with username and password
2. **Login** — `POST /login` with your credentials
3. **Authorize** — Click 🔒 **Authorize** button (top right), paste your `access_token`
4. **Test** — Now you can call any protected route

---

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [SQLite](https://www.sqlite.org/)
- [Pydantic v2](https://docs.pydantic.dev/)
- [python-jose](https://python-jose.readthedocs.io/) — JWT tokens
- [bcrypt](https://pypi.org/project/bcrypt/) — Password hashing
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Environment variables