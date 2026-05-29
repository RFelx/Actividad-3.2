from datetime import datetime
from dtos.product.product_response import ProductResponseDTO


product_data: ProductResponseDTO = [
    ProductResponseDTO(
        id=1,
        barcode='1234567890',
        name='Gansito',
        description= 'Pan relleno de chocolate',
        brand='Bimbo',
        price='15.99',
        stock='1000',
        active=True,
        created_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        updated_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00")
    ),
    ProductResponseDTO(
        id=2,
        barcode='3214567890',
        name='Soda 1L',
        description= 'Bebida Gaseosa',
        brand='Caco Cola',
        price='30.99',
        stock='1000',
        active=True,
        created_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        updated_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00")
    )
]