from fastapi import HTTPException

from starlette import status

from datetime import datetime, timezone

from dtos.sales.sales_response import SalesReponseDTO
from dtos.sales.sales_create import SalesCreateDTO
from dtos.sales.sales_update import SalesUpdateDTO

from services.location_service import LocationService

# Simulated data - DELETE LATER
from simulations.sales_data import sales_data
sales = sales_data

class SalesService:
    
    @staticmethod
    def get_sale():
        active_sale = [s for s in sales if s.status == "Procesado"] #debido a que no estoy usando un bool, estoy poniendo que la condicion sea el estado de procesado
        return active_sale
    
    @staticmethod
    def find_sale(sale_id: int):
        sale: SalesReponseDTO = next((s for s in sales if s.id == sale_id), None)
        
        if not sale:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Sale not found"
            )
        
        return sale
    
    @staticmethod
    def create_sale(dto: SalesCreateDTO):    
 
        sale_id = max((s.id for s in sales), default = 0) + 1
        
        # Verificar que exista la localizacion, esto usando la id en simulaciones
        LocationService.find_location(location_id = dto.location_id)
        

        now = datetime.now(timezone.utc)
        
      
        sale = SalesReponseDTO(
            id = sale_id,
            folio = dto.folio,
            location_id = dto.location_id,
            datetime = now,
            total = dto.total,
            status = dto.status,
            created_at = now,
            updated_at = now
        )
        
  
        sales.append(sale)
        
        return sale
    
    @staticmethod
    def update_sale(dto: SalesUpdateDTO):
  
        sale: SalesReponseDTO = SalesService.find_sale(sale_id = dto.id)
        
        #se verifica de nuevo la existencia de la localizacion
        LocationService.find_location(location_id = dto.location_id)
    
   
        sale.folio = dto.folio
        sale.location_id = dto.location_id
        sale.datetime = dto.datetime
        sale.total = dto.total
        sale.status = dto.status
        location.updated_at = datetime.now(timezone.utc)
        
        return sale
    
    
    @staticmethod
    def delete_sale(sale_id: int):
        sale: SalesReponseDTO = SalesService.find_sale(sale_id = sale_id)
            
        sale.status = 'Canceled' #debido a que en status de venta no estoy manejando un bool, solamente dejo un string
        sale.updated_at = datetime.now(timezone.utc)
        
        return sale