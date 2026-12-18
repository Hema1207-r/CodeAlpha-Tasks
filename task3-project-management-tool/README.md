# CodeAlpha Task 3 — Project Management Tool

A collaborative project and task management application inspired by Trello. Users can create projects, add team members, assign tasks, track task progress and communicate through task comments.

## Features
- User registration, login and logout
- Create projects with descriptions
- Add existing registered users as project members
- Create tasks and assign them to project members
- Task priorities: Low, Medium and High
- Optional task due dates
- Kanban-style task columns: To Do, In Progress and Completed
- Update task status
- Add comments to tasks
- Project dashboard with task and member counts
- SQLite database for development

## Technology
- Python and Django
- HTML templates and CSS
- SQLite
- WhiteNoise and Gunicorn for deployment support

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create a virtual environment: `python -m venv .venv`
4. Activate it: Windows `.venv\Scripts\activate`; macOS/Linux `source .venv/bin/activate`.
5. Install packages: `pip install -r requirements.txt`
6. Create database tables: `python manage.py migrate`
7. (Optional) Create an admin account: `python manage.py createsuperuser`
8. Start the server: `python manage.py runserver`
9. Visit `http://127.0.0.1:8000/` and register an account.

## Suggested test checklist
- Register two different user accounts.
- Create a project with the first account.
- Add the second account using its username.
- Create tasks with different priorities and due dates.
- Assign a task to the second member.
- Move tasks between To Do, In Progress and Completed.
- Add comments to tasks.
- Confirm a non-owner cannot add additional team members.
- Confirm users outside the project cannot open its task board.

## Repository and deployment
Push the project files (not just the ZIP) to a GitHub repository. GitHub stores source code; it does not run the Django backend. Use a Python web host such as Render for deployment, configure environment variables and a persistent database, then test the live URL.

## Security notes
The development `SECRET_KEY` and SQLite configuration are not production secrets or a durable production database. Before public deployment, set a private `SECRET_KEY`, `DEBUG=False`, correct `ALLOWED_HOSTS`, HTTPS/CSRF settings, and a persistent production database. Never commit passwords or `.env` files.
