from __future__ import annotations

import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.params import Depends

from adapters.adapters import SportsProvider, OpenLigaAdapter
from models.request.generic import GenericRequest
from models.request.operation_types import OperationTypes
from models.response.get_league_matches import (
    GetLeagueMatchesResponse,
)
from models.response.list_leagues import ListLeaguesResponse

app = FastAPI()

load_dotenv()
base_url = os.getenv("BASE_URL")


@app.post("/proxy/execute")
def create(
    item: GenericRequest,
    provider: SportsProvider = Depends(lambda: OpenLigaAdapter()),
) -> list[ListLeaguesResponse] | list[GetLeagueMatchesResponse]:
    if item.operation_type == OperationTypes.list_leagues:
        raw_data = provider.get_leagues()
        return [ListLeaguesResponse.model_validate(league) for league in raw_data]

    elif item.operation_type == OperationTypes.get_league_matches:
        shortcut = item.payload.get("leagueShortcut")
        season = item.payload.get("leagueSeason")

        if not shortcut or not season:
            raise HTTPException(
                status_code=400,
                detail="Missing leagueShortcut or leagueSeason in payload",
            )

        raw_data = provider.get_matches(shortcut, season)
        return [GetLeagueMatchesResponse.model_validate(match) for match in raw_data]

    raise HTTPException(status_code=500)
