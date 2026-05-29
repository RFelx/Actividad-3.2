from datetime import datetime
from dtos.sales.sales_response import SalesReponseDTO


sales_data: SalesReponseDTO = [
    SalesReponseDTO(
        id=1,
        folio=1,
        location_id=1,
        datetime=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        total = 100.99,
        status= 'Procesado',
        created_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        updated_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00")
    ),
    SalesReponseDTO(
        id=2,
        folio=2,
        location_id=2,
        datetime=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        total = 90.99,
        status= 'Pendiente',
        created_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00"),
        updated_at=datetime.fromisoformat("2026-05-21T18:45:55+00:00")
    )
]