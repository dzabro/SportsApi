import time
import uuid

from fastapi import Request

from logger import logger


async def logging_middleware(request: Request, call_next):

    request_id = request.headers.get(
        "X-Request-ID",
        str(uuid.uuid4())
    )

    request.state.request_id = request_id

    start_time = time.time()

    body = await request.body()

    body_preview = body.decode("utf-8", errors="ignore")[:200]

    logger.info(
        f"requestId={request_id} "
        f"event=request_in "
        f"method={request.method} "
        f"path={request.url.path} "
        f"bodySize={len(body)} "
        f"bodyPreview={body_preview}"
    )

    response = await call_next(request)

    latency_ms = round((time.time() - start_time) * 1000, 2)

    logger.info(
        f"requestId={request_id} "
        f"event=request_out "
        f"statusCode={response.status_code} "
        f"latencyMs={latency_ms}"
    )

    return response