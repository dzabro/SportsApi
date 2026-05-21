from typing import Any

from fastapi import HTTPException
from logger import AuditLogger
from models.request.generic import GenericRequest
from models.request.operation_types import OperationTypes
from adapters.adapters import SportsProvider
from models.response.get_league_matches import GetLeagueMatchesResponse
from models.response.list_leagues import ListLeaguesResponse


class ProxyService:
    def __init__(self, provider: SportsProvider, audit: AuditLogger):
        self.provider = provider
        self.audit = audit

    def execute(self, payload: GenericRequest) -> Any:

        op = payload.operation_type

        self.audit.info(operationType=op)

        if op == OperationTypes.list_leagues:
            self.audit.info(validation="pass")

            data = self.provider.get_leagues()

            self.audit.info(provider="OpenLiga", outcome="success", upstreamStatus=200)

            return [ListLeaguesResponse.model_validate(league) for league in data]
        if op == OperationTypes.get_league_matches:
            shortcut = payload.payload.get("leagueShortcut")
            season = payload.payload.get("leagueSeason")

            if not shortcut or not season:
                self.audit.warning(
                    validation="fail", reason="missing leagueShortcut or leagueSeason"
                )

                raise HTTPException(
                    status_code=400, detail="Missing leagueShortcut or leagueSeason"
                )

            self.audit.info(validation="pass")

            data = self.provider.get_matches(shortcut, season)

            self.audit.info(
                provider=self.provider.__class__.__name__,
                outcome="success",
                upstreamStatus=200,
            )

            return [GetLeagueMatchesResponse.model_validate(match) for match in data]

        if op == OperationTypes.get_match:
            match_id = payload.payload.get("matchId")
            if not match_id:
                self.audit.warning(validation="fail", reason="missing matchId")
                raise HTTPException(status_code=400, detail="Missing matchId")

            self.audit.info(validation="pass")

            data = self.provider.get_match(match_id)

            self.audit.info(
                provider=self.provider.__class__.__name__,
                outcome="success",
                upstreamStatus=200,
            )

            return GetLeagueMatchesResponse.model_validate(data)

        self.audit.warning(validation="fail", reason="unknown operation")
        raise HTTPException(status_code=400, detail="Unknown operation type")
