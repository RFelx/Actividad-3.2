from fastapi import HTTPException

from starlette import status

from datetime import datetime, timezone

from dtos.sd.sd_response import SDResponseDTO
from dtos.sd.sd_create import SDCreateDTO
from dtos.sd.sd_update import SDUpdateDTO

from services.product_service import ProductService
from services.sales_services import SalesService #ya que saledetail toma la ID de otras dos entidades, aqui se llaman tanto a product como a sales


from simulations.sd_data import sd_data
sds = sd_data

class SDService:
    
    @staticmethod
    def get_sd():
        active_sd = [s for s in sds] #aqui directamente no se me ocurrio que poner como condicion, asi que devuelve todo
        return sds
    
    @staticmethod
    def find_sd(sd_id: int):
        sd: SDResponseDTO = next((s for s in sds if s.id == sd_id), None)
        
        if not sd:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Sale Detail not found"
            )
        
        return sd
    
    @staticmethod
    def create_sd(dto: SDCreateDTO):    
         # Get the maximum ID - DELETE LATER
        sd_id = max((s.id for s in sds), default = 0) + 1
        
 
        ProductService.find_product(product_id = dto.product_id)
        SalesService.find_sale(sale_id= dto.sale_id)  # se buscan ambos ids 
        

        sd = SDResponseDTO(
            id = sd_id,
            sale_id = dto.sale_id,
            product_id = dto.product_id,
            quantity = dto.quantity,
            unit_price = dto.unit_price,
            subtotal = dto.subtotal,
            status= dto.status
        )
        
        sds.append(sd)
        
        # Return result
        return sd
    
    @staticmethod
    def update_sd(dto: SDUpdateDTO):

        sd: SDResponseDTO = SDService.find_sd(sd_id = dto.id)
        
        ProductService.find_product(product_id = dto.product_id)
        SalesService.find_sale(sale_id= dto.sale_id) 

        # Update data
        sd.sale_id = dto.sale_id
        sd.product_id = dto.product_id
        sd.quantity = dto.quantity
        sd.unit_price = dto.unit_price
        sd.subtotal = dto.subtotal
        sd.status = dto.status

        return sd
    
    
    @staticmethod
    def delete_sd(sd_id: int):
        sd: SDResponseDTO = SDService.find_sd(sd_id = sd_id)
            
        sd.status = False
        
        return sd