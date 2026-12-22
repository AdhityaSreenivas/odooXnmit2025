# SynergySphere

**A team collaboration backend: projects, members, tasks and task comments behind a JWT-secured REST API.**

Built for the **Odoo x NMIT Hackathon 2025**. This repository holds the FastAPI backend, a PostgreSQL schema
and a Docker Compose setup. The React frontend folder is still the starter app: no screens are built yet.

`Python 3.11` · `FastAPI` · `SQLAlchemy 2` · `PostgreSQL 15` · `JWT (python-jose)` · `bcrypt (passlib)` · `Docker Compose`

---

## Contents

- [What works today](#what-works-today)
- [Quick start with Docker](#quick-start-with-docker)
- [Run the API without Docker](#run-the-api-without-docker)
- [Configuration](#configuration)
- [API reference](#api-reference)
- [Data model](#data-model)
- [Repository map](#repository-map)
- [Roadmap](#roadmap)
- [Team and license](#team-and-license)

## What works today

| Area | Status |
|---|---|
| Sign-up, sign-in (JWT bearer tokens, 60-minute expiry), current user | Working |
| Projects: create, list your own, view with members and tasks, update, delete | Working; only a project's admin can change or delete it |
| Project members: add and remove, with a role (`admin` or `member`) | Working; the creator becomes `admin` |
| Tasks: create, list per project, view, update, delete; assignee, due date, status `To-Do` / `In Progress` / `Done` | Working |
| Task comments: add, list, edit and delete your own | Working |
| Frontend | Not started (Create React App starter page) |
| Notifications, real-time updates, progress charts | Not built yet (see [Roadmap](#roadmap)) |

Every endpoint except register and login needs an `Authorization: Bearer <token>` header.

## Quick start with Docker

```bash
git clone https://github.com/AdhityaSreenivas/odooXnmit2025.git
cd odooXnmit2025
cp .env.example .env          # set POSTGRES_PASSWORD and JWT_SECRET
docker compose up --build
```

| Service | URL |
|---|---|
| API | <http://localhost:8000> |
| Interactive API docs (Swagger UI) | <http://localhost:8000/docs> |
| Frontend (starter page) | <http://localhost:3000> |
| PostgreSQL | `localhost:5432` |

Tables are created automatically on start-up (`backend/app/core/init_db.py`). The backend and frontend folders
are mounted into the containers, so code changes reload without a rebuild.

Try it in Swagger UI: call `POST /auth/register`, then press **Authorize** and sign in with your e-mail as the
username.

## Run the API without Docker

```bash
cd backend
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export POSTGRES_USER=... POSTGRES_PASSWORD=... POSTGRES_DB=synergysphere POSTGRES_HOST=localhost JWT_SECRET=...
uvicorn app.main:app --reload
```

## Configuration

All settings are environment variables, read in `backend/app/config.py`. `.env.example` lists them.

| Variable | Used for | Default if unset |
|---|---|---|
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Database credentials (also used by the `db` container) | `user`, `pass`, `db` |
| `POSTGRES_HOST` | Database host: `db` inside Compose, `localhost` otherwise | `db` |
| `JWT_SECRET` | Signs access tokens (HS256) | `supersecret`, so always set it |

## API reference

| Method | Path | What it does |
|---|---|---|
| POST | `/auth/register` | Create an account: `{name, email, password}` |
| POST | `/auth/login` | Form fields `username` (e-mail) and `password`; returns `{access_token, token_type}` |
| GET | `/auth/me` | The signed-in user |
| GET | `/users/` | All users |
| GET / PUT / DELETE | `/users/{user_id}` | View a user; update or delete your own account |
| POST / GET | `/projects/` | Create a project (you become its admin) / list projects you belong to |
| GET / PUT / DELETE | `/projects/{project_id}` | Project with members and tasks / update / delete (admin only) |
| POST | `/projects/{project_id}/members` | Add a member: `{user_id, role}` (admin only) |
| DELETE | `/projects/{project_id}/members/{user_id}` | Remove a member (admin only) |
| POST / GET | `/projects/{project_id}/tasks` | Create a task / list a project's tasks |
| GET / PUT / DELETE | `/tasks/{task_id}` | Task with assignee and comments / update any fields / delete |
| POST / GET | `/tasks/{task_id}/comments` | Add a comment / list comments |
| PUT / DELETE | `/comments/{comment_id}` | Edit or delete your own comment |

Request and response shapes are in Swagger UI at `/docs` and in [backend/endpoints.md](backend/endpoints.md).

## Data model

```
User ──< ProjectMembership >── Project ──< Task ──< Comment >── User
 (role: admin | member)                     │
                                            └── assignee ── User
```

| Table | Key columns |
|---|---|
| `users` | `id`, `name`, `email` (unique), `hashed_password` |
| `projects` | `id`, `name`, `description`, `created_at` |
| `project_memberships` | `user_id`, `project_id`, `role` |
| `tasks` | `id`, `title`, `description`, `due_date`, `status`, `project_id`, `assignee_id` |
| `comments` | `id`, `content`, `task_id`, `user_id`, `created_at`, `updated_at` |

Deleting a project also deletes its memberships, tasks and their comments.

## Repository map

```
odooXnmit2025/
├── docker-compose.yaml      db (postgres:15), backend (uvicorn :8000), frontend (react-scripts :3000)
├── .env.example             Environment variables to copy into .env
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── endpoints.md         Plain-text API notes
│   └── app/
│       ├── main.py          FastAPI app; mounts the routers
│       ├── config.py        Settings from environment variables
│       ├── api/             One router per resource: auth, users, projects, tasks, comment
│       ├── core/            database.py (engine, session), security.py (hashing, JWT, current user), init_db.py
│       ├── models/          SQLAlchemy tables: user, project, membership, task, comment
│       └── schemas/         Pydantic request and response models, one file per resource
└── frontend/                Create React App starter (Dockerfile for dev, Dockerfile.prod serves a build with nginx)
```

**Adding an endpoint:** add the route in `backend/app/api/<resource>.py`, its request and response models in
`backend/app/schemas/<resource>.py`, and protect it with `Depends(get_current_user)` from
`app.core.security`. Routers for projects, auth and users are mounted with a prefix in `app/main.py`; the task
and comment routers use full paths.

## Roadmap

- Frontend screens: sign-in, project list, task board, task detail with comments
- Due-date reminders and assignment notifications
- Progress view per project
- Database migrations with Alembic (already in `requirements.txt`) instead of `create_all`
- Automated tests

## Team and license

Built by Adhitya Sreenivas and Adarsh Ravikumar. Released under the [MIT License](LICENSE).
