# Limkokwing Library API (FastAPI)

Simple and secure API prototype for:
- searching books
- borrowing and returning books
- tracking overdue items and fines
- handling concurrent user actions with asynchronous code

## Project Structure

- `main.py` - FastAPI app with endpoints
- `simulate_async.py` - async script simulating concurrent borrow/return actions
- `API_DESIGN.md` - Part A endpoint design + diagram guide
- `REFLECTION.md` - Part C reflection + SDG alignment
- `.gitignore`
- `requirements.txt`

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run API

```bash
uvicorn main:app --reload
```

Open:
- Swagger UI: `http://127.0.0.1:8000/docs`

## Endpoints

- `GET /books` - search by title, author, category
- `POST /borrow` - borrow a book
- `POST /return` - return a book and calculate fines
- `GET /overdue` - list overdue books

## Run Async Simulation

```bash
python simulate_async.py
```

This script uses `asyncio` + `await` to demonstrate multiple users borrowing and returning at the same time.

## Suggested Screenshots for Submission

1. Terminal after running `uvicorn main:app --reload`
2. Swagger UI showing `/books`, `/borrow`, `/return`, `/overdue`
3. Terminal output from `python simulate_async.py` showing concurrent borrow/return logs

## GitHub Submission Checklist

- [ ] source code pushed
- [ ] `README.md` included
- [ ] `.gitignore` included
- [ ] repository title and description added
