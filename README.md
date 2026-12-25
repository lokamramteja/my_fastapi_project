# FastAPI CRUD API with SQLite & SQLModel

A lightweight RESTful CRUD API built with *FastAPI, **SQLModel, and **SQLite*, featuring automatic interactive documentation via Swagger UI.

## Features
- *Full CRUD Operations:* Create, read, update, and delete items (GET, POST, PUT, DELETE).
- *Persistent Storage:* Automatically creates and stores data in a local SQLite database (database.db).
- *Data Validation:* Uses SQLModel/Pydantic schemas for request validation and partial updates (ItemUpdate).
- *Interactive Docs:* Built-in Swagger UI at /docs.

## Tech Stack
- Python 3.13+
- FastAPI
- SQLModel & SQLAlchemy
- Uvicorn
- SQLite

## Quick Start

1. *Clone the repository:*
   bash
   git clone https://github.com
   cd my_fastapi_project
   

2. *Create and activate a virtual environment:*
   bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   

3. *Install dependencies:*
   bash
   pip install -r requirements.txt
   

4. *Run the development server:*
   bash
   uvicorn main:app --reload
   

5. *Explore the API:*
   Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| GET | / | Health check message |
| POST | /items/ | Create a new item |
| GET | /items/ | Retrieve all saved items |
| GET | /items/{item_id} | Retrieve a single item by ID |
| PUT | /items/{item_id} | Update an existing item |
| DELETE | /items/{item_id} | Delete an item by ID |