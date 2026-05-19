from __future__ import annotations

import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI

from models.request.generic import GenericRequest
from models.request.operation_types import OperationTypes
from models.response.list_leagues import LeagueSports, ListLeaguesResponse

app = FastAPI()

load_dotenv()
url = os.getenv("BASE_URL")+"/getavailableleagues"


@app.post("/proxy/execute")
def create(item: GenericRequest) -> list[ListLeaguesResponse]:
    if item.operation_type == OperationTypes.list_leagues:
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
