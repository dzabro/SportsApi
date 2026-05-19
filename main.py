from __future__ import annotations

import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

from models.request.generic import GenericRequest
from models.request.operation_types import OperationTypes
from models.response.list_leagues import LeagueSports, ListLeaguesResponse

app = FastAPI()

load_dotenv()
base_url = os.getenv("BASE_URL")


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


@app.post("/proxy/execute")
def create(
        item: GenericRequest,
) -> list[ListLeaguesResponse] | list[GetLeagueMatchesResponse]:
    if item.operation_type == OperationTypes.list_leagues:
        url = base_url + "/getavailableleagues"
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

    if item.operation_type == OperationTypes.get_league_matches:
        url = (
                base_url
                + f"/getmatchdata/{item.payload['leagueShortcut']}/{item.payload['leagueSeason']}"
        )

        response = httpx.get(url, follow_redirects=True)
        return [
            GetLeagueMatchesResponse(
                matchID=match["matchID"],
                matchDateTime=match["matchDateTime"],
                timeZoneID=match["timeZoneID"],
                leagueId=match["leagueId"],
                leagueName=match["leagueName"],
                leagueSeason=match["leagueSeason"],
                leagueShortcut=match["leagueShortcut"],
                matchDateTimeUTC=match["matchDateTimeUTC"],
                group=MatchGroup(
                    groupID=match["group"]["groupID"],
                    groupName=match["group"]["groupName"],
                    groupOrderID=match["group"]["groupOrderID"],
                ),
                team1=Team(
                    teamId=match["team1"]["teamId"],
                    teamName=match["team1"]["teamName"],
                    teamIconUrl=match["team1"]["teamIconUrl"],
                    teamGroupName=match["team1"]["teamGroupName"],
                    shortName=match["team1"]["shortName"],
                ),
                team2=Team(
                    teamId=match["team2"]["teamId"],
                    teamName=match["team2"]["teamName"],
                    teamIconUrl=match["team2"]["teamIconUrl"],
                    teamGroupName=match["team2"]["teamGroupName"],
                    shortName=match["team2"]["shortName"],
                ),
                lastUpdateDateTime=match["lastUpdateDateTime"],
                matchIsFinished=match["matchIsFinished"],
                matchResults=[
                    MatchResult(
                        resultID=result["resultID"],
                        resultName=result["resultName"],
                        pointsTeam1=result["pointsTeam1"],
                        pointsTeam2=result["pointsTeam2"],
                        resultOrderID=result["resultOrderID"],
                        resultTypeID=result["resultTypeID"],
                        resultDescription=result["resultDescription"],
                    )
                    for result in match["matchResults"]
                ],
                goals=match["goals"],
                location=match["location"],
                numberOfViewers=match["numberOfViewers"],
            )
            for match in response.json()
        ]

    return []



