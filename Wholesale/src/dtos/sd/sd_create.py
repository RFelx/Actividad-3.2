from pydantic import BaseModel, Field, EmailStr

class SDCreateDTO(BaseModel):
    sale_id: int
    product_id: int
    quantity: int
    unit_price: float
    subtotal: float
    status: bool