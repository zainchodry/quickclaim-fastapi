# 📘 PlanWise – Smart Daily Task & Goal Planner API

PlanWise is a FastAPI-based RESTful API that helps users stay productive by managing long-term goals and breaking them into daily tasks. It supports goal setting, task scheduling, completion tracking, and productivity summary—all powered by FastAPI.

---

## 🚀 Features

- 🔐 JWT Authentication (Register/Login)
- 🎯 Goal Creation with Deadline
- 🧠 Automatic Task Breakdown based on Deadline
- ✅ Task Completion Tracking
- 📅 Daily Task List
- 📊 Productivity Summary (Total, Completed, Pending)
- 🧪 Built-in Swagger UI for testing

---

## 🏗️ Tech Stack

- FastAPI
- SQLAlchemy (ORM)
- SQLite (or switchable to PostgreSQL)
- JWT Auth (via `python-jose`)
- Pydantic
- Passlib (Password Hashing)

---

## 📁 Project Structure

```
planwise/
├── app/
│   ├── main.py              # FastAPI app entry
│   ├── database.py          # DB engine & session setup
│   ├── models.py            # SQLAlchemy models (User, Goal, Task)
│   ├── schemas.py           # Pydantic schemas for validation
│   ├── auth.py              # Auth routes and token logic
│   ├── utils.py             # Task scheduling utility
│   └── routers/
│       ├── goals.py         # Goal APIs
│       └── tasks.py         # Task APIs
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

### 🔧 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 🛠️ 2. Run the server

```bash
uvicorn app.main:app --reload
```

### 🔗 Access Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## 🔐 Auth API

### ✅ Register

**POST** `/auth/register`

```json
{
  "username": "zainrazzaq",
  "password": "securepass"
}
```

### ✅ Login

**POST** `/auth/token`

**Form Data**:
- username
- password

**Returns JWT Token**

---

## 🎯 Goal API

### ✅ Create Goal

**POST** `/goals/`

```json
{
  "title": "Learn FastAPI",
  "total_tasks": 5,
  "deadline": "2025-08-14"
}
```

### ✅ Get All Goals

**GET** `/goals/`

Returns all goals with their tasks.

---

## ✅ Task API

### ✅ Auto Generate Tasks

**POST** `/tasks/auto/{goal_id}`

Auto-creates tasks based on deadline and task count.

### ✅ Complete Task

**POST** `/tasks/{task_id}/complete`

Marks a task as done.

### ✅ Get Today’s Tasks

**GET** `/tasks/today`

Get tasks due today.

### ✅ Summary

**GET** `/tasks/summary`

Returns total, completed, and pending task count.

---

## 📦 Requirements

```
fastapi
uvicorn
sqlalchemy
pydantic
passlib[bcrypt]
python-jose
python-dotenv
```

---

## 🧪 Testing

Use Postman or Swagger UI to test all routes. Ensure you set the **Authorization header** as:

```
Authorization: Bearer <your_jwt_token>
```

---

## 🧠 Future Enhancements

- Priority Levels (High/Med/Low)
- Email Reminders (with BackgroundTasks)
- Task Reordering
- Calendar Sync or Frontend Integration

---

## 👨‍💻 Author

**Zain Razzaq** – Full-Stack Django & FastAPI Developer  
GitHub: [github.com/zainrazzaq](https://github.com/zainrazzaq)

---

## 📄 License

This project is licensed under the MIT License.