from __future__ import annotations

import os
from dataclasses import dataclass

from typing import Protocol, Any

import httpx
from dotenv import load_dotenv

load_dotenv()


class SportsProvider(Protocol):
    def get_leagues(self) -> list[dict[str, Any]]:
        pass

    def get_matches(self, shortcut: str, season: str) -> list[dict[str, Any]]:
        pass


@dataclass
class OpenLiga:
    base_url: str | None = None

    def __post_init__(self):
        if not self.base_url:
            self.base_url = os.getenv("BASE_URL", "https://api.openligadb.de")

    def get_leagues(self) -> list[dict[str, Any]]:
        url = f"{self.base_url}/getavailableleagues"
        response = httpx.get(url, follow_redirects=True)
        return response.json()

    def get_matches(self, shortcut: str, season: str) -> list[dict[str, Any]]:
        url = f"{self.base_url}/getmatchdata/{shortcut}/{season}"
        response = httpx.get(url, follow_redirects=True)
        return response.json()


def get_provider() -> SportsProvider:
    provider_name = os.getenv("SPORTS_PROVIDER")

    if provider_name == "OpenLiga":
        return OpenLiga()

    raise ValueError(f"Unknown sports provider configured: {provider_name}")
