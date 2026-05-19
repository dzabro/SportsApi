from __future__ import annotations

from pydantic import BaseModel


class ListLeaguesResponse(BaseModel):
    leagueId: int
    leagueName: str
    leagueShortcut: str
    leagueSeason: str
    sport: LeagueSports


class LeagueSports(BaseModel):
    sportId: int
    sportName: str
