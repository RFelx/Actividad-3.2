from pydantic import BaseModel, Field, EmailStr
from datetime import datetime


# se creo la entidad siguiendo especificaciones, no estaba seguro de que poner en status, ya que a diferencia de activo, hay varios estatuses para una transaccion, como podria ser cancelado, reembolsado, procesado o pendiente
class SalesReponseDTO(BaseModel):
    id: int
    folio: int
    location_id: int
    datetime: datetime
    total: float
    status: str
    created_at: datetime
    updated_at: datetime