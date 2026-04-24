# 🚀 Mini Auth API (FastAPI + PostgreSQL)

## 📌 Overview

This project is a **basic authentication backend system** built using FastAPI. It allows users to **sign up and log in**, with secure password handling and database integration.

---

## 🧠 What This Project Teaches

* Building REST APIs with FastAPI
* Structuring a backend using a **modular architecture**
* Using **PostgreSQL** with SQLAlchemy
* Implementing **user authentication (signup/login)**
* Password hashing with bcrypt (via Passlib)
* Dependency Injection in FastAPI
* Request validation using Pydantic

---

## ⚙️ Tech Stack

* **Backend Framework:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Validation:** Pydantic
* **Security:** Passlib (bcrypt)

---

## 📁 Project Structure

```
app/
│── main.py
│
├── core/
│   └── security.py        # Password hashing
│
├── db/
│   └── database.py        # DB connection
│
└── modules/
    └── user/
        ├── model.py       # User table
        ├── schema.py      # Request/response models
        ├── service.py     # Business logic
        └── route.py       # API routes
```

---

## 🔑 Features

* ✅ User Signup
* ✅ User Login
* ✅ Password Hashing
* ✅ Database Integration
* ✅ API Documentation (/docs)

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install fastapi uvicorn sqlalchemy psycopg2-binary passlib[bcrypt] pydantic[email]
```

### 2. Set up PostgreSQL

* Create a database (e.g. `mini_auth`)
* Update your DB URL in config

Example:

```
postgresql://postgres:yourpassword@localhost:5432/mini_auth
```

### 3. Run server

```
uvicorn app.main:app --reload
```

### 4. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 🧪 API Endpoints

### 🔹 Signup

```
POST /users/signup
```

Request:

```json
{
  "email": "test@gmail.com",
  "password": "123456"
}
```

---

### 🔹 Login

```
POST /users/login
```

Request:

```json
{
  "email": "test@gmail.com",
  "password": "123456"
}
```

---

## 🎯 Use Case

This project acts as a **foundation for any real-world application** where user authentication is required, such as:

* Web apps
* Mobile apps
* SaaS platforms
* E-learning systems

---

## 🚀 Next Improvements

* JWT Authentication
* Role-based access (Admin/User)
* Email verification
* Refresh tokens
* Docker support

---

## 👨‍💻 Author

Nishant Das

---

## ⭐ Summary

A beginner-friendly backend project that demonstrates how to build a **secure, scalable authentication system** using FastAPI and PostgreSQL.
