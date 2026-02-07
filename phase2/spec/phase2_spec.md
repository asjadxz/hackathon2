# Phase II: Full-Stack Todo Web Application Specification

## Objective
Transform the Phase I console todo app into a multi-user full-stack web application with persistent storage.

## Core Features
- Add, View, Update, Delete, Mark Complete
- User authentication (signup/signin) using JWT

## Tech Stack
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT)

## API Endpoints
- GET /api/{user_id}/tasks
- POST /api/{user_id}/tasks
- GET /api/{user_id}/tasks/{id}
- PUT /api/{user_id}/tasks/{id}
- DELETE /api/{user_id}/tasks/{id}
- PATCH /api/{user_id}/tasks/{id}/complete

## Security
- JWT token required for all endpoints
- Only allow access to tasks belonging to the logged-in user
