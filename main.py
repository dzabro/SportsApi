import uuid
from typing import Any

from fastapi import Depends, FastAPI
from pydantic import BaseModel

from models.request.generic import GenericRequest
from adapters.adapters import SportsProvider, get_provider
from service import ProxyService
from logger import AuditLogger

app = FastAPI()


class GenericResponse(BaseModel):
    status: str = "success"
    code: int
    data: Any


@app.post("/proxy/execute", response_model=GenericResponse)
def create(
    payload: GenericRequest,
    provider: SportsProvider = Depends(get_provider),
):
    audit = AuditLogger(request_id=str(uuid.uuid4()))

    service = ProxyService(provider=provider, audit=audit)

    result = service.execute(payload=payload)

    return GenericResponse(status="success", code=200, data=result)
