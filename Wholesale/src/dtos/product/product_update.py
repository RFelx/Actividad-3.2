from pydantic import BaseModel, Field, EmailStr

class ProductUpdateDTO(BaseModel):
    id: int
    barcode : str
    name : str
    description : str
    brand : str
    price : float
    stock : int