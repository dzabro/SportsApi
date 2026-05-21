# SportsAPI Reverse Proxy

This service is a small FastAPI-based reverse proxy for external sports APIs.

It exposes a single endpoint (`POST /proxy/execute`) that accepts an `operationType` and payload, validates the request, routes it through a decision mapper, invokes a provider adapter, and returns a normalized response.

The current provider implementation uses OpenLigaDB.

## Features

- Single generic proxy endpoint
- Schema-driven operation routing
- Provider adapter abstraction
- Structured audit logging
- Request/response middleware logging
- Configurable retry and backoff support
- Normalized API responses

## Project Structure

```text
app/
├── adapters/
├── models/
├── service.py
├── logger.py
├── main.py
```

- `main.py` → FastAPI entrypoint
- `service.py` → decision mapper and proxy logic
- `adapters/` → provider abstraction and OpenLiga implementation
- `models/` → request and response schemas
- `logger.py` → Audit and Logging layer

## How To Run

Install dependencies
```bash
make install
```

Run application:
```bash
make run
```
Swagger UI:
```text
http://127.0.0.1:8000/docs
```


## API Endpoint

### POST /proxy/execute

Request format:

GetLeagueMatches
```json
{
  "operationType": "GetLeagueMatches",
  "payload": {
    "leagueShortcut": "bl1",
    "leagueSeason": "2007"
  }
}
```

ListLeagues
```json
{
  "operation_type": "ListLeagues",
  "payload": {}
}

```

GetMatch
```json
{
  "operation_type": "GetMatch",
  "payload": {
    "matchId": 625
  }
}
```

GetTeam
```GET /api/getteam/{teamId}``` - endpoint did not return data for given Postman request:
https://www.openligadb.de/api/getteam/16
therefor it's not implemented in Service. 


## Decision Mapper

The proxy service uses a simple decision mapper based on `operationType`.

The mapper is responsible for:

- validating operation payloads
- selecting the correct provider adapter method
- normalizing provider responses
- returning consistent response structures

Each supported operation maps to a specific provider method.

## Adapter Pattern

The service defines a provider-agnostic `SportsProvider` interface.

OpenLigaDB is implemented as an adapter that conforms to this interface.

All OpenLiga-specific URLs and request logic are isolated inside the adapter layer, allowing another provider implementation to replace OpenLiga without changing proxy or decision logic.


## Rate Limiting & Backoff

Provider retry and backoff settings are configurable through environment variables or config constants.
Service provides default values for each variable if environment variables are not provided

Supported settings:

- requests per second
- retry attempts
- exponential backoff delay
- jitter

## Example Logs

2026-05-21 12:12:30,145 INFO:sports_proxy:requestId=a951b496-abc6-44d6-9991-2033fda82290 level=INFO operationType=OperationTypes.list_leagues
2026-05-21 12:12:30,145 INFO:sports_proxy:requestId=a951b496-abc6-44d6-9991-2033fda82290 level=INFO validation=pass
2026-05-21 12:12:30,601 INFO:httpx:HTTP Request: GET https://api.openligadb.de/getavailableleagues "HTTP/1.1 200 OK"
2026-05-21 12:12:30,898 INFO:sports_proxy:requestId=a951b496-abc6-44d6-9991-2033fda82290 level=INFO provider=OpenLiga outcome=success upstreamStatus=200

