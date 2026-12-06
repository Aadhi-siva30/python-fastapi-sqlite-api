"""FastAPI inventory API with SQLite storage and API-key protected routes."""
from contextlib import asynccontextmanager
import sqlite3
from typing import AsyncIterator

from fastapi import Depends, FastAPI, HTTPException, Response, status

from auth import require_api_key
from database import get_db, init_db
from schemas import ItemCreate, ItemRead, ItemUpdate


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    init_db()
    yield


app = FastAPI(
    title="Module 05 Inventory API",
    description="A learning REST API with SQLite CRUD, request validation, and API-key authentication.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["health"])
def health_check():
    """Public endpoint to confirm that the API is running."""
    return {"status": "ok"}


@app.get("/items", response_model=list[ItemRead], tags=["items"])
def list_items(
    _: None = Depends(require_api_key),
    db: sqlite3.Connection = Depends(get_db),
):
    rows = db.execute("SELECT id, name, description, quantity, price FROM items ORDER BY id").fetchall()
    return [dict(row) for row in rows]


@app.get("/items/{item_id}", response_model=ItemRead, tags=["items"])
def get_item(
    item_id: int,
    _: None = Depends(require_api_key),
    db: sqlite3.Connection = Depends(get_db),
):
    row = db.execute(
        "SELECT id, name, description, quantity, price FROM items WHERE id = ?",
        (item_id,),
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return dict(row)


@app.post("/items", response_model=ItemRead, status_code=status.HTTP_201_CREATED, tags=["items"])
def create_item(
    item: ItemCreate,
    _: None = Depends(require_api_key),
    db: sqlite3.Connection = Depends(get_db),
):
    cursor = db.execute(
        "INSERT INTO items (name, description, quantity, price) VALUES (?, ?, ?, ?)",
        (item.name, item.description, item.quantity, item.price),
    )
    db.commit()
    row = db.execute(
        "SELECT id, name, description, quantity, price FROM items WHERE id = ?",
        (cursor.lastrowid,),
    ).fetchone()
    return dict(row)


@app.put("/items/{item_id}", response_model=ItemRead, tags=["items"])
def update_item(
    item_id: int,
    item: ItemUpdate,
    _: None = Depends(require_api_key),
    db: sqlite3.Connection = Depends(get_db),
):
    cursor = db.execute(
        "UPDATE items SET name = ?, description = ?, quantity = ?, price = ? WHERE id = ?",
        (item.name, item.description, item.quantity, item.price, item_id),
    )
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    db.commit()
    row = db.execute(
        "SELECT id, name, description, quantity, price FROM items WHERE id = ?",
        (item_id,),
    ).fetchone()
    return dict(row)


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["items"])
def delete_item(
    item_id: int,
    _: None = Depends(require_api_key),
    db: sqlite3.Connection = Depends(get_db),
):
    cursor = db.execute("DELETE FROM items WHERE id = ?", (item_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
