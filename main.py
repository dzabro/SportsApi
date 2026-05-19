from __future__ import annotations
import httpx
from dataclasses import dataclass
from enum import Enum
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

url = "https://www.openligadb.de/api/getavailableleagues"


class ListLeaguesResponse(BaseModel):
    leagueId: int
    leagueName: str
    leagueShortcut: str
    leagueSeason: str
    sport: LeagueSports


class LeagueSports(BaseModel):
    sportId: int
    sportName: str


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
def create(item: Item) -> list[ListLeaguesResponse]:
    if item.operation_type == Operations.list_leagues:
        response = httpx.get(url, follow_redirects=True)

        return [
            ListLeaguesResponse(
                leagueId=league["leagueId"],
                leagueName=league["leagueName"],
                leagueShortcut=league["leagueShortcut"],
                leagueSeason=league["leagueSeason"],
                sport=LeagueSports(
                    sportId=league["sport"]["sportId"],
                    sportName=league["sport"]["sportName"],
                ),
            )
            for league in response.json()
        ]
    return []
