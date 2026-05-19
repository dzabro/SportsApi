from __future__ import annotations

from pydantic import BaseModel


class GetLeagueMatchesResponse(BaseModel):
    matchID: int
    matchDateTime: str
    timeZoneID: str
    leagueId: int
    leagueName: str
    leagueSeason: int
    leagueShortcut: str
    matchDateTimeUTC: str
    group: MatchGroup
    team1: Team
    team2: Team
    lastUpdateDateTime: str
    matchIsFinished: bool
    matchResults: list[MatchResult]
    goals: list
    location: str | None
    numberOfViewers: str | None


class MatchGroup(BaseModel):
    groupName: str
    groupOrderID: int
    groupID: int


class Team(BaseModel):
    teamId: int
    teamName: str
    shortName: str
    teamIconUrl: str
    teamGroupName: str | None


class MatchResult(BaseModel):
    resultID: int
    resultName: str
    pointsTeam1: int
    pointsTeam2: int
    resultOrderID: int
    resultTypeID: int
    resultDescription: str
