from __future__ import annotations

import os
from dataclasses import dataclass

from typing import Protocol, Any

import httpx
from dotenv import load_dotenv

from adapters.provider_config import ProviderConfig, RateLimiter, sleep_backoff

load_dotenv()


class SportsProvider(Protocol):
    def get_leagues(self) -> list[dict[str, Any]]:
        pass

    def get_matches(self, shortcut: str, season: str) -> list[dict[str, Any]]:
        pass

    def get_match(self, match_id: str) -> dict[str, Any]:
        pass


@dataclass
class OpenLiga:
    base_url: str | None = "https://api.openligadb.de"

    def __post_init__(self):
        self.config = ProviderConfig()
        self.rate_limiter = RateLimiter(self.config.max_requests_per_second)

        self.client = httpx.Client(follow_redirects=True, timeout=5)

    def _request(self, path: str) -> Any:
        url = f"{self.base_url}{path}"

        last_error = None

        for attempt in range(self.config.max_retries):
            try:
                self.rate_limiter.acquire()

                response = self.client.get(url)

                if response.status_code in (429, 500, 502, 503, 504):
                    raise Exception(f"retryable status {response.status_code}")

                response.raise_for_status()
                return response.json()

            except Exception as e:
                last_error = e
                sleep_backoff(attempt, self.config.base_backoff)

        raise last_error

    def get_leagues(self) -> list[dict[str, Any]]:
        return self._request("/getavailableleagues")

    def get_matches(self, shortcut: str, season: str) -> list[dict[str, Any]]:
        return self._request(f"/getmatchdata/{shortcut}/{season}")

    def get_match(self, match_id: str) -> dict[str, Any]:
        return self._request(f"/getmatchdata/{match_id}")


def get_provider() -> SportsProvider:
    provider_name = os.getenv("SPORTS_PROVIDER", "OpenLiga")

    if provider_name == "OpenLiga":
        return OpenLiga()

    raise ValueError(f"Unknown sports provider configured: {provider_name}")
