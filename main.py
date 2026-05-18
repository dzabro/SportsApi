from dataclasses import dataclass
from enum import Enum
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@dataclass
class Operations(str, Enum):
    list_leagues = "ListLeagues"
    get_league_matches = "GetLeagueMatches"
    get_team = "GetTeam"
    get_match = "GetMatch"


class Item(BaseModel):
    operation_type: Operations
    payload: dict[str, Any]


@app.post("/proxy/execute")
def create(item: Item) -> dict[str, Any]:
    return {"message": "Hello"}
