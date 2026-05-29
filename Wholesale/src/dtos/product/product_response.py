from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class ProductResponseDTO(BaseModel):
    id: int
    barcode : str
    name : str
    description : str
    brand : str
    price : float
    stock : int
    active : bool
    created_at: datetime
    updated_at: datetime

    #Para la creacion de estos DTOs he usado como referencia los demas DTOs vistos en clase