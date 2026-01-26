# Task Manager API

A robust backend service for task management, built with **FastAPI**. This project demonstrates a clean, modular architecture for building scalable RESTful APIs with integrated authentication and task CRUD operations.

## Features
- **Modular Architecture:** Organized into API routes, services, models, and schemas for high maintainability.
- **Authentication:** Secure user authentication and authorization (JWT-ready).
- **Task Management:** Full CRUD (Create, Read, Update, Delete) functionality for tasks.
- **Auto-Generated Documentation:** Interactive API docs provided by Swagger UI and ReDoc.

## Project Structure
```
task_manager/
├── api/v1/       # Route definitions (Auth, Tasks)
├── models/       # Database models
├── schemas/      # Pydantic data validation schemas
├── services/     # Business logic layer
└── main.py       # Application entry point
```

## Tech Stack
- **Framework:** FastAPI
- **Language:** Python 3.x
- **Validation:** Pydantic

## Getting Started
1. Clone the repository:
   ```bash
   git clone https://github.com/mumarijaz2025-eng/task_manager_assignment.git
   cd task_manager_assignment
   ```
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn
   ```
3. Run the server:
   ```bash
   uvicorn task_manager.main:app --reload
   ```
4. Access the API documentation at `http://127.0.0.1:8000/docs`.
