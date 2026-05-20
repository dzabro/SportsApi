import uuid
import time
import json
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from logger import logger

from models.request.operation_types import OperationTypes


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))

        body_bytes = await request.body()

        async def receive():
            return {"type": "http.request", "body": body_bytes}

        request._receive = receive

        payload_data = json.loads(body_bytes) if body_bytes else {}

        operation_type_raw = payload_data.get("operation_type", "unknown")

        inner_payload = (
            payload_data.get("payload", {})
            if isinstance(payload_data.get("payload"), dict)
            else {}
        )

        validation_outcome = "pass"
        reasons = []

        if operation_type_raw == OperationTypes.get_league_matches:
            if not (
                inner_payload.get("leagueShortcut")
                and inner_payload.get("leagueSeason")
            ):
                validation_outcome = "fail"
                reasons.append("Missing leagueShortcut or leagueSeason")

        elif operation_type_raw == OperationTypes.list_leagues:
            pass

        else:
            validation_outcome = "fail"
            reasons.append("Unknown operation type")

        response = await call_next(request)
        latency = (time.perf_counter() - start_time) * 1000

        target_url = "unknown"
        if operation_type_raw == OperationTypes.list_leagues:
            target_url = "/getavailableleagues"
        elif (
            operation_type_raw == OperationTypes.get_league_matches
            and validation_outcome == "pass"
        ):
            target_url = f"/getmatchdata/{inner_payload.get('leagueShortcut')}/{inner_payload.get('leagueSeason')}"

        logger.info(
            f"Audit log for {operation_type_raw}",
            extra={
                "extra_info": {
                    "requestId": request_id,
                    "operationType": str(operation_type_raw),
                    "validation_outcome": validation_outcome,
                    "validation_reasons": reasons,
                    "selected_provider": "OpenLigaAdapter",
                    "target_url": target_url,
                    "upstream_status_code": response.status_code,
                    "upstream_latency_ms": f"{latency:.2f}",
                    "final_outcome": "success"
                    if response.status_code < 400
                    else f"error_{response.status_code}",
                }
            },
        )

        response.headers["X-Request-ID"] = request_id
        return response
