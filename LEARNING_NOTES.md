# Module 05 learning notes — Python Application Development

## 1. REST API basics

An API exposes routes (URLs) that clients can call with HTTP methods. This project uses:

- `GET` to read items.
- `POST` to create an item.
- `PUT` to replace an item's fields.
- `DELETE` to remove an item.

Common results include `200` for a successful read/update, `201` for a created record, `204` for a successful deletion with no response body, `401` for missing/invalid authentication, `404` when an item is missing, and `422` when input fails validation.

## 2. FastAPI routes

A route decorator such as `@app.get('/items')` connects an HTTP method and path to a Python function. `/{item_id}` is a path parameter. FastAPI also creates interactive API documentation at `/docs`.

## 3. SQLite and SQL CRUD

SQLite stores data in a local database file without running a separate database server. The app creates an `items` table with `id`, `name`, `description`, `quantity`, and `price` columns. SQL `INSERT`, `SELECT`, `UPDATE`, and `DELETE` statements implement CRUD. The `?` placeholders bind values safely instead of constructing SQL by joining strings.

## 4. Pydantic validation

Pydantic models describe the expected request shape. `Field(min_length=1)`, `Field(ge=0)`, and maximum lengths reject invalid values. FastAPI returns a validation response when the JSON body doesn't match the model.

## 5. API-key authentication

The client sends `X-API-Key` in the HTTP request header. The app compares it against an `API_KEY` environment variable. Keep real keys out of source code and GitHub. This simple example teaches the request flow; it is not a complete production login or authorization system.

## 6. Endpoint testing

`TestClient` sends requests to the app in tests without starting a real web server. The test suite checks successful and unsuccessful responses, request validation, and CRUD. A temporary database keeps each test run separate from the local database.

## How to explain the project

1. Start the FastAPI app and open `/docs`.
2. Add an item with POST and the `X-API-Key` header.
3. Read it with GET, edit it with PUT, and remove it with DELETE.
4. Explain how SQLite stores the record and Pydantic checks input.
5. Run `pytest -q` and describe which endpoint behaviors are checked.
