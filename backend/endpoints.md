====
AUTH
====

1. POST /auth/register
   Register a new user
   [name, email, password] -> [id, name, email]

2. POST /auth/login
   Login and get JWT (form fields: username, password)
   [username (email), password] -> [access_token, token_type]

3. GET /auth/me
   Get current logged-in user info
   [] -> user info

=====
USERS
=====

1. GET /users
   List all users
   [] -> list of users

2. GET /users/{user_id}
   Get user by ID
   [] -> user info

3. PUT /users/{user_id}
   Update user info (only your own account)
   [name, email] -> updated user info

4. DELETE /users/{user_id}
   Delete a user (only your own account)
   [] -> success / fail message

========
PROJECTS
========
1. POST /projects
   Create a new project
   [name, description] -> project info

2. GET /projects
   Get all projects that user is part of
   [] -> list of projects

3. GET /projects/{project_id}
   Get project details
   [] -> Project info, members, task

4. PUT /projects/{project_id}
   Update project info
   [name, description] -> Updated project info

5. DELETE /projects/{project_id}
   Delete a project
   [] -> Success / fail

6. POST /projects/{project_id}/members
   Add member to project
   [user_id, role] -> membership info

7. DELETE /projects/{project_id}/members/{user_id}
   Remove member from project
   [] -> success / fail message

=====
TASKS
=====

1. POST /projects/{project_id}/tasks
   Create a new task for a project
   [title, description, assignee_id, due_date, status] → Task info

2. GET /projects/{project_id}/tasks
   Get all tasks for a project
   [] → List of tasks with details

3. GET /tasks/{task_id}
   Get task details
   [] → Task info, assignee, status, comments

4. PUT /tasks/{task_id}
   Update a task
   [title, description, assignee_id, due_date, status] → Updated task info

5. DELETE /tasks/{task_id}
   Delete a task
   [] → Success / fail message


========
COMMENTS
========
1. POST /tasks/{task_id}/comments
   Add a comment to a task
   [content] → Comment info

2. GET /tasks/{task_id}/comments
   Get all comments for a task
   [] → List of comments with author and timestamp

3. PUT /comments/{comment_id}
   Update a comment
   [content] → Updated comment info

4. DELETE /comments/{comment_id}
   Delete a comment
   [] → Success / fail message
