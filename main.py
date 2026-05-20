from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.params import Depends

from adapters.adapters import OpenLiga, SportsProvider, get_provider
from models.request.generic import GenericRequest
from models.request.operation_types import OperationTypes
from models.response.get_league_matches import (
    GetLeagueMatchesResponse,
)
from models.response.list_leagues import ListLeaguesResponse

from middleware import AuditMiddleware

app = FastAPI()

app.add_middleware(AuditMiddleware)


@app.post("/proxy/execute")
def create(
    request: GenericRequest,
    provider: SportsProvider = Depends(get_provider),
) -> list[ListLeaguesResponse] | list[GetLeagueMatchesResponse]:
    if request.operation_type == OperationTypes.list_leagues:
        raw_data = provider.get_leagues()
        return [ListLeaguesResponse.model_validate(league) for league in raw_data]

    elif request.operation_type == OperationTypes.get_league_matches:
        shortcut = request.payload.get("leagueShortcut")
        season = request.payload.get("leagueSeason")

        if not shortcut or not season:
            raise HTTPException(
                status_code=400,
                detail="Missing leagueShortcut or leagueSeason in payload",
            )

        raw_data = provider.get_matches(shortcut, season)
        return [GetLeagueMatchesResponse.model_validate(match) for match in raw_data]

    raise HTTPException(status_code=400, detail="Unknown operation type")
