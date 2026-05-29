from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class SalesCreateDTO(BaseModel):
    folio: int
    location_id: int
    datetime: datetime
    total: float
    status: str