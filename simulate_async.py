from __future__ import annotations

import asyncio
from datetime import date, timedelta
from typing import Dict, List

from main import BorrowRequest, ReturnRequest, borrow_book, books, borrow_records, return_book


async def user_borrow_flow(user_id: int, book_id: int, delay: float) -> Dict[str, object]:
    await asyncio.sleep(delay)
    result = await borrow_book(BorrowRequest(user_id=user_id, book_id=book_id, days=3))
    print(f"[BORROW] User {user_id}: {result}")
    return result


async def user_return_flow(user_id: int, book_id: int, delay: float) -> Dict[str, object]:
    await asyncio.sleep(delay)
    result = await return_book(ReturnRequest(user_id=user_id, book_id=book_id))
    print(f"[RETURN] User {user_id}: {result}")
    return result


async def run_simulation() -> None:
    print("Initial copies for Book 1:", books[1].available_copies)

    borrow_tasks: List[asyncio.Task[Dict[str, object]]] = [
        asyncio.create_task(user_borrow_flow(user_id=101, book_id=1, delay=0.1)),
        asyncio.create_task(user_borrow_flow(user_id=102, book_id=1, delay=0.2)),
    ]
    await asyncio.gather(*borrow_tasks)

    # Force one record overdue for demo purposes.
    if borrow_records:
        borrow_records[0].due_date = date.today() - timedelta(days=2)

    return_tasks: List[asyncio.Task[Dict[str, object]]] = [
        asyncio.create_task(user_return_flow(user_id=101, book_id=1, delay=0.1)),
        asyncio.create_task(user_return_flow(user_id=102, book_id=1, delay=0.2)),
    ]
    await asyncio.gather(*return_tasks)

    print("Final copies for Book 1:", books[1].available_copies)


if __name__ == "__main__":
    asyncio.run(run_simulation())
