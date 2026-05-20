import uuid

from fastapi import Request, Depends, FastAPI
from models.request.generic import GenericRequest
from adapters.adapters import SportsProvider, get_provider
from service import ProxyService
from logger import AuditLogger

app = FastAPI()

@app.post("/proxy/execute")
def create(
    payload: GenericRequest,
    provider: SportsProvider = Depends(get_provider),
):
    request_id = str(uuid.uuid4())
    audit = AuditLogger(request_id)

    service = ProxyService(provider, audit)

    result = service.execute(payload)

    return result