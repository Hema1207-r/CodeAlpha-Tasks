# CodeAlpha Task 2 — Social Media Platform

A beginner-friendly full-stack social networking application built with Django, HTML, CSS and JavaScript. Users can register, create a profile, publish posts, follow other users, like posts and comment.

## Features
- User registration, login and logout
- User profiles with editable bios
- Create and delete text posts, with optional image URL
- Explore registered users
- Follow and unfollow users
- Like and unlike posts
- Comment on posts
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
4. Activate it: Windows ` .venv\Scripts\activate `; macOS/Linux `source .venv/bin/activate`.
5. Install packages: `pip install -r requirements.txt`
6. Create database tables: `python manage.py migrate`
7. (Optional) Create an admin account: `python manage.py createsuperuser`
8. Start the server: `python manage.py runserver`
9. Visit `http://127.0.0.1:8000/` and register an account.

## Suggested test checklist
- Register two different users and log in.
- Edit the bio on each profile.
- Publish a post and verify it appears in the feed.
- Follow the other user and verify their posts appear in your feed.
- Like/unlike a post and add a comment.
- Delete your own post and verify it disappears.
- Confirm one user cannot delete another user's post.

## Repository and deployment
Push the project files (not just the ZIP) to a GitHub repository. GitHub stores source code; it does not run the Django backend. Use a Python web host such as Render for deployment, configure environment variables and a persistent database, then test the live URL.

## Security notes
The development `SECRET_KEY` and SQLite configuration are not production secrets or a durable production database. Before public deployment, set a private `SECRET_KEY`, `DEBUG=False`, correct `ALLOWED_HOSTS`, HTTPS/CSRF settings, and a persistent production database. Never commit passwords or `.env` files.
