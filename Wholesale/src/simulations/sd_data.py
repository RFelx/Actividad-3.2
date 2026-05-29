from dtos.sd.sd_response import SDResponseDTO


sd_data: SDResponseDTO = [
    SDResponseDTO(
        id=1,
        sale_id= 1,
        product_id= 1,
        quantity= 1,
        unit_price= 15.99,
        subtotal= 15.99,
        status=True
    ),
    SDResponseDTO(
        id=2,
        sale_id= 2,
        product_id= 2,
        quantity= 2,
        unit_price= 30.99,
        subtotal= 61.98,
        status= True
    )
]

#Creo debi haber considerado un poco mas los precios para que fueran acordes, pero bueno, seguimos en pruebas