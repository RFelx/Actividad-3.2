from fastapi import APIRouter

from starlette import status

from typing import List

from services.sales_services import SalesService
from dtos.sales.sales_response import SalesReponseDTO
from dtos.sales.sales_create import SalesCreateDTO
from dtos.sales.sales_update import SalesUpdateDTO

# Import router
router = APIRouter(
    prefix = "/sales",
    tags = ["Sales"]
)


@router.get("/", response_model = List[SalesReponseDTO], status_code = status.HTTP_200_OK)
def get_sale():
    return SalesService.get_sale()

@router.get("/{sale_id}", response_model = SalesReponseDTO, status_code = status.HTTP_200_OK)
def find_sale(sale_id: int):
    return SalesService.find_sale(sale_id = sale_id)

@router.post("/", response_model = SalesReponseDTO, status_code = status.HTTP_201_CREATED)
def create_sale(data: SalesCreateDTO):
    return SalesService.create_sale(dto = data)

@router.put("/", response_model = SalesReponseDTO, status_code = status.HTTP_202_ACCEPTED)
def update_sale(data: SalesUpdateDTO):
    return SalesService.update_sale(dto = data)

@router.delete("/{sale_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_sale(sale_id: int):

    SalesService.delete_sale(sale_id = sale_id)