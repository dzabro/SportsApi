import uuid

from fastapi import Depends, FastAPI

from models.request.generic import GenericRequest
from adapters.adapters import SportsProvider, get_provider
from models.response.generic import GenericResponse
from service import ProxyService
from logger import AuditLogger

app = FastAPI()


@app.post("/proxy/execute", response_model=GenericResponse)
def create(
    payload: GenericRequest,
    provider: SportsProvider = Depends(get_provider),
):
    audit = AuditLogger(request_id=str(uuid.uuid4()))

    service = ProxyService(provider=provider, audit=audit)

    result = service.execute(payload=payload)

    return GenericResponse(data=result)
