from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class SalesUpdateDTO(BaseModel):
    id: int
    folio: int
    location_id: int
    datetime: datetime
    total: float
    status: str