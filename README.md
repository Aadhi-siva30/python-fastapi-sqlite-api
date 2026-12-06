# Module 05 — FastAPI + SQLite Inventory API

A learning REST API that demonstrates FastAPI routing, HTTP methods, SQLite persistence, SQL CRUD, API-key authentication, Pydantic request validation, interactive API docs, and endpoint tests.

## Features

- `GET /health` public health check.
- Authenticated `GET /items` and `GET /items/{item_id}` to read records.
- Authenticated `POST /items`, `PUT /items/{item_id}`, and `DELETE /items/{item_id}` for CRUD.
- SQLite database and parameterized SQL statements.
- `X-API-Key` header check for item routes.
- Request validation: name length, non-negative quantity/price, and maximum field sizes.
- Pytest endpoint tests using FastAPI's `TestClient` and a temporary database.

## Run locally on Mac/Linux

1. Install Python 3.10 or newer.
2. Open Terminal in this folder.
3. Create and activate a virtual environment:
   `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `python -m pip install -r requirements.txt`
5. Set a local demo API key in this Terminal window: `export API_KEY='module5-demo-key'`
6. Start the API: `uvicorn main:app --reload`
7. Open `http://127.0.0.1:8000/docs` in a browser.

## Run locally on Windows

1. Create and activate a virtual environment: `py -m venv .venv` then `.venv\\Scripts\\activate`
2. Install packages: `py -m pip install -r requirements.txt`
3. Set a local demo key in Command Prompt: `set API_KEY=module5-demo-key`
4. Start the API: `py -m uvicorn main:app --reload`
5. Open `http://127.0.0.1:8000/docs`.

## Try the endpoints in Swagger UI

1. In `/docs`, expand an item endpoint and click **Try it out**.
2. Enter `module5-demo-key` in the `X-API-Key` header field when prompted.
3. For `POST /items`, try this JSON body:
   `{"name":"Notebook","description":"A5 ruled","quantity":12,"price":45.5}`
4. Copy the returned `id` and use it in the GET, PUT, and DELETE path fields.
5. Try a negative `quantity` to see schema validation reject it with HTTP 422.
6. Stop the server with Ctrl+C. The local database is `items.db` and is ignored by Git.

## Run endpoint tests

With the virtual environment active, run `pytest -q`. The tests check the health route, missing-key rejection, CRUD routes, not-found behavior, and input validation. Tests use a temporary database so they do not alter the local `items.db`.

FastAPI's official testing guide uses `TestClient` with pytest; see the [FastAPI testing docs](https://fastapi.tiangolo.com/tutorial/testing/).

## Publish to GitHub

Create a public repository named `python-fastapi-sqlite-api`. Upload the project files (including `tests/`), commit them, then publish. Do not upload `.env`, API keys, or the generated `items.db` file.

## Learning-demo limits

This project uses a simple API key from an environment variable to teach request authentication. It is for local learning only. Do not use the demo key for a public deployment or real user data. A production service needs stronger secret management, HTTPS, user authorization, rate limiting, and additional security review.
