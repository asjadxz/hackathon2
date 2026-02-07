# Phase II Plan: Full-Stack Todo Web Application

## Backend
- Setup FastAPI project
- Create models: User, Task
- Configure Neon PostgreSQL connection
- Implement CRUD endpoints for tasks
- Add JWT auth middleware
- Filter tasks by authenticated user

## Frontend
- Setup Next.js App Router project
- Pages: /signup, /signin, /tasks
- Components: TaskList, TaskItem, TaskForm
- API client to call backend endpoints with JWT
- Responsive styling with Tailwind CSS

## Database
- users: id, email, name, created_at
- tasks: id, user_id, title, description, completed, created_at, updated_at
- Indexes: tasks.user_id, tasks.completed

## Tasks
- Backend: models, endpoints, JWT auth
- Frontend: pages, components, API integration
- Connect frontend ↔ backend
- Test all CRUD + authentication
