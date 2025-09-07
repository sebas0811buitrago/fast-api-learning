from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()


@app.post("/items/")
async def create_item(item: Item):
    return item

# curl -X POST "http://localhost:8000/items/" \
#      -H "Content-Type: application/json" \
#      -d '{
#        "name": "Laptop",
#        "price": 999.99
#      }'