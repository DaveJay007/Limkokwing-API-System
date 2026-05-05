from __future__ import annotations

import asyncio
from datetime import date, timedelta
from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field


app = FastAPI(
    title="Limkokwing Library API",
    description="Simple asynchronous API for searching, borrowing, and returning books.",
    version="1.0.0",
)


class Book(BaseModel):
    id: int
    title: str
    author: str
    category: str
    available_copies: int


class BorrowRequest(BaseModel):
    user_id: int = Field(..., gt=0)
    book_id: int = Field(..., gt=0)
    days: int = Field(default=7, ge=1, le=30)


class ReturnRequest(BaseModel):
    user_id: int = Field(..., gt=0)
    book_id: int = Field(..., gt=0)


class BorrowRecord(BaseModel):
    user_id: int
    book_id: int
    due_date: date
    returned: bool = False
    fine_amount: float = 0.0


books: Dict[int, Book] = {
    1: Book(
        id=1,
        title="Python for Creative Minds",
        author="Aina Zul",
        category="Programming",
        available_copies=2,
    ),
    2: Book(
        id=2,
        title="Digital Media Fundamentals",
        author="Rahman Lee",
        category="Multimedia",
        available_copies=1,
    ),
    3: Book(
        id=3,
        title="Business Communication Essentials",
        author="Siti Hana",
        category="Management",
        available_copies=3,
    ),
}

borrow_records: List[BorrowRecord] = []
records_lock = asyncio.Lock()


@app.get("/books", response_model=List[Book])
async def search_books(
    title: Optional[str] = Query(default=None),
    author: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
) -> List[Book]:
    results = list(books.values())

    if title:
        results = [b for b in results if title.lower() in b.title.lower()]
    if author:
        results = [b for b in results if author.lower() in b.author.lower()]
    if category:
        results = [b for b in results if category.lower() == b.category.lower()]

    return results


@app.post("/borrow")
async def borrow_book(request: BorrowRequest) -> Dict[str, object]:
    async with records_lock:
        book = books.get(request.book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")

        if book.available_copies <= 0:
            raise HTTPException(status_code=409, detail="No copies available")

        book.available_copies -= 1
        due = date.today() + timedelta(days=request.days)
        record = BorrowRecord(user_id=request.user_id, book_id=request.book_id, due_date=due)
        borrow_records.append(record)

        return {
            "message": "Book borrowed successfully",
            "user_id": request.user_id,
            "book_id": request.book_id,
            "due_date": due.isoformat(),
        }


@app.post("/return")
async def return_book(request: ReturnRequest) -> Dict[str, object]:
    async with records_lock:
        book = books.get(request.book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")

        for record in borrow_records:
            if (
                record.user_id == request.user_id
                and record.book_id == request.book_id
                and not record.returned
            ):
                record.returned = True
                book.available_copies += 1

                overdue_days = max((date.today() - record.due_date).days, 0)
                fine = float(overdue_days * 1.5)
                record.fine_amount = fine

                return {
                    "message": "Book returned successfully",
                    "overdue_days": overdue_days,
                    "fine_amount": fine,
                }

    raise HTTPException(status_code=404, detail="Active borrow record not found")


@app.get("/overdue")
async def get_overdue() -> Dict[str, object]:
    today = date.today()
    overdue = []

    for record in borrow_records:
        if not record.returned and record.due_date < today:
            overdue_days = (today - record.due_date).days
            fine = float(overdue_days * 1.5)
            overdue.append(
                {
                    "user_id": record.user_id,
                    "book_id": record.book_id,
                    "due_date": record.due_date.isoformat(),
                    "overdue_days": overdue_days,
                    "estimated_fine": fine,
                }
            )

    return {"count": len(overdue), "items": overdue}
