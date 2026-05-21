from typing import Any

from pydantic import BaseModel


class GenericResponse(BaseModel):
    status: str = "success"
    code: int = 200
    data: Any
