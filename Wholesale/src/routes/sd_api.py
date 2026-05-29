from fastapi import APIRouter

from starlette import status

from typing import List

from services.sd_service import SDService
from dtos.sd.sd_response import SDResponseDTO
from dtos.sd.sd_create import SDCreateDTO
from dtos.sd.sd_update import SDUpdateDTO

# Import router
router = APIRouter(
    prefix = "/sd",
    tags = ["Sale Details"]
)


@router.get("/", response_model = List[SDResponseDTO], status_code = status.HTTP_200_OK)
def get_sd():
    return SDService.get_sd()

@router.get("/{sale_id}", response_model = SDResponseDTO, status_code = status.HTTP_200_OK)
def find_sd(sd_id: int):
    return SDService.find_sd(sd_id = sd_id)

@router.post("/", response_model = SDResponseDTO, status_code = status.HTTP_201_CREATED)
def create_sd(data: SDCreateDTO):
    return SDService.create_sd(dto = data)

@router.put("/", response_model = SDResponseDTO, status_code = status.HTTP_202_ACCEPTED)
def update_sd(data: SDUpdateDTO):
    return SDService.update_sd(dto = data)

@router.delete("/{sd_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_sd(sd_id: int):

    SDService.delete_sd(sd_id = sd_id)