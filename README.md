# Task Manager API

Simple REST API built with FastAPI, SQLAlchemy and PostgreSQL.  
The project demonstrates CRUD operations and basic backend architecture.

---

# Features

- Create task
- Get all tasks
- Get task by ID
- Update task (PUT)
- Partial update (PATCH)
- Delete task
- PostgreSQL integration
- Environment variables support (.env)

---

# Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- python-dotenv

---

# Project Structure


task-manager/
│
├── main.py # FastAPI routes
├── database.py # Database connection
├── models.py # SQLAlchemy models
├── schemas.py # Pydantic schemas
├── create_tables.py # Database initialization
├── .env # Environment variables
├── requirements.txt
└── README.md


---

# Setup Instructions

## 1. Clone repository

```bash
git clone https://github.com/your-username/task-manager-api.git
cd task-manager-api
2. Create virtual environment
python -m venv venv

Activate:

Windows:

venv\Scripts\activate
3. Install dependencies
python -m pip install -r requirements.txt
4. Create .env file
DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager
5. Create database tables
python create_tables.py
6. Run server
python -m uvicorn main:app --reload
API Endpoints
Create task

POST /tasks

{
  "title": "Task title",
  "description": "Task description"
}
Get all tasks

GET /tasks

Optional:
GET /tasks?done=true

Get task by ID

GET /tasks/{task_id}

Update task

PUT /tasks/{task_id}

Partial update

PATCH /tasks/{task_id}

Delete task

DELETE /tasks/{task_id}

Notes
PostgreSQL must be running locally
Database must exist before running create_tables.py
Never commit .env file to repository
Future improvements
Authentication (JWT)
User system
Pagination
Filtering and sorting
Docker support