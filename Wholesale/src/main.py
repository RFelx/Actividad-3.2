from fastapi import FastAPI
from routes import client_api, location_api, product_api, sales_api, sd_api
app = FastAPI(
    title= "Wholesale System",
    description= "API Service",
    version= "1.0.0"
)

#endpoint de entrada o de raiz
@app.get("/")
def read_root():
    return {"Hello": "World"}

#endpoints

app.include_router(client_api.router)
app.include_router(location_api.router)
app.include_router(product_api.router)
app.include_router(sales_api.router)
app.include_router(sd_api.router)