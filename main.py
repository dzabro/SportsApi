from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    operation_type: str
    payload: dict[str, Any]

@app.post("/proxy/execute")
def create(item: Item) -> dict[str, Any]:
    return {"message": "Hello"}