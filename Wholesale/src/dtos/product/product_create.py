from pydantic import BaseModel, Field, EmailStr


class ProductCreateDTO(BaseModel):
    barcode : str
    name : str
    description : str
    brand : str
    price : float
    stock : int