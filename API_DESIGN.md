# Part A - API Design

## Proposed Endpoints

### 1) `GET /books`
**Purpose:** Search books by title, author, or category.

**Inputs (query params):**
- `title` (optional): partial title
- `author` (optional): partial author name
- `category` (optional): exact category

**Example request:**
`GET /books?title=python&category=Programming`

**Example output:**
```json
[
  {
    "id": 1,
    "title": "Python for Creative Minds",
    "author": "Aina Zul",
    "category": "Programming",
    "available_copies": 2
  }
]
```

---

### 2) `POST /borrow`
**Purpose:** Allow a user to borrow one book copy if available.

**Inputs (JSON body):**
- `user_id` (integer)
- `book_id` (integer)
- `days` (integer, optional, default 7)

**Example request body:**
```json
{
  "user_id": 204,
  "book_id": 2,
  "days": 10
}
```

**Example output:**
```json
{
  "message": "Book borrowed successfully",
  "user_id": 204,
  "book_id": 2,
  "due_date": "2026-05-15"
}
```

---

### 3) `POST /return`
**Purpose:** Mark a borrowed book as returned and calculate overdue fine.

**Inputs (JSON body):**
- `user_id` (integer)
- `book_id` (integer)

**Example request body:**
```json
{
  "user_id": 204,
  "book_id": 2
}
```

**Example output:**
```json
{
  "message": "Book returned successfully",
  "overdue_days": 2,
  "fine_amount": 3.0
}
```

---

### 4) `GET /overdue`
**Purpose:** List currently overdue books with estimated fines.

**Inputs:** none

**Example request:**
`GET /overdue`

**Example output:**
```json
{
  "count": 1,
  "items": [
    {
      "user_id": 101,
      "book_id": 1,
      "due_date": "2026-05-01",
      "overdue_days": 4,
      "estimated_fine": 6.0
    }
  ]
}
```

## Client-API-Server Interaction Sketch (for hand-drawn diagram)

Draw this flow in your notebook/paper:

1. **Client (Staff Web/App UI)** sends HTTP request  
   Example: `POST /borrow` with JSON body.
2. **FastAPI Layer (Library API)** validates input, checks book stock, updates borrow records.
3. **In-memory/Data Storage (Server Side)** stores books, users, borrow records.
4. API sends JSON response back to client (success/failure, due date, fine info).

You can draw 3 boxes:
- Box 1: Client
- Box 2: FastAPI Server
- Box 3: Data Store

Use arrows:
- Client -> API (`GET/POST requests`)
- API -> Data Store (`read/write`)
- Data Store -> API (`query results`)
- API -> Client (`JSON response`)
