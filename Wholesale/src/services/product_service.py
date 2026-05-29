from fastapi import HTTPException

from starlette import status

from datetime import datetime, timezone

from dtos.product.product_response import ProductResponseDTO
from dtos.product.product_create import ProductCreateDTO
from dtos.product.product_update import ProductUpdateDTO

# Simulated data - DELETE LATER
from simulations.product_data import product_data
products = product_data

class ProductService:
    
    @staticmethod
    def get_product():
        active_product = [p for p in products if p.active]
        return active_product
    
    @staticmethod
    def find_product(product_id: int):
        product: ProductResponseDTO = next((p for p in products if p.id == product_id), None)
        
        if not product:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Product not found"
            )
        
        return product
    
    @staticmethod
    def create_product(dto: ProductCreateDTO):
         # Get the maximum ID - DELETE LATER
        product_id = max((p.id for p in products), default = 0) + 1
        

        now = datetime.now(timezone.utc)
        
        #Se crea producto con los datos de productcreatedto
        product = ProductResponseDTO(
            id = product_id,
            barcode = dto.barcode,
            name = dto.name,
            description = dto.description,
            brand = dto.brand,
            price = dto.price,
            stock = dto.stock,
            active = True,
            created_at = now,
            updated_at = now
        )
        
        # Insertar producto
        products.append(product)
        
        return product
    
    @staticmethod
    def update_product(dto: ProductUpdateDTO):
        # Aqui se esta usando el dto de product update, asi que los datos seran unicamente los que se encuentran ahi dentro
        #solo no se actualiza ID ya que con eso se esta realizando la busqueda, mas aparte no habria mucho motivo en actualizar una ID
        product: ProductResponseDTO = ProductService.find_product(product_id = dto.id)
    

        product.barcode = dto.barcode
        product.name = dto.name
        product.description = dto.description
        product.brand = dto.brand
        product.price = dto.price
        product.stock = dto.stock
        product.updated_at = datetime.now(timezone.utc)
        
        return product
    
    
    @staticmethod
    def delete_product(product_id: int):
        product: ProductResponseDTO = ProductService.find_product(product_id = product_id)
            
        product.active = False
        product.updated_at = datetime.now(timezone.utc)
        
        return product