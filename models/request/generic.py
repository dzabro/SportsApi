from __future__ import annotations

from typing import Any

from pydantic import BaseModel

from models.request.operation_types import OperationTypes


class GenericRequest(BaseModel):
    operation_type: OperationTypes
    payload: dict[str, Any]
