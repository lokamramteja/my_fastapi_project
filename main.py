from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Define the expected JSON shape using Pydantic
class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

# Temporary in-memory list to act like a database
items_db = []

@app.get("/")
def home():
    return {"message": "API is running"}

# 2. POST route: Accepts a JSON body validated against the Item class
@app.post("/items/")
def create_item(item: Item):
    items_db.append(item)
    return {"status": "added", "item": item}

# 3. GET route: Uses a path parameter ({item_id}) and optional query parameter (?q=)
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}