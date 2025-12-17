# URL Shortener

A backend URL shortening service built using FastAPI and SQLite.

## Features
- Generate short URLs from long URLs
- Redirect short URLs to original websites
- Track number of clicks
- RESTful API design

## Tech Stack
- Python
- FastAPI
- SQLite
- SQLAlchemy

## How to Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
