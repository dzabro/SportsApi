from __future__ import annotations

from enum import Enum


class OperationTypes(str, Enum):
    list_leagues = "ListLeagues"
    get_league_matches = "GetLeagueMatches"
    get_team = "GetTeam"
    get_match = "GetMatch"
