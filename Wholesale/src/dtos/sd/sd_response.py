from pydantic import BaseModel, Field, EmailStr

#datos establecidos acorde a las especificaciones de la actividad en plataforma

class SDResponseDTO(BaseModel):
    id: int
    sale_id: int
    product_id: int
    quantity: int
    unit_price: float
    subtotal: float
    status: bool