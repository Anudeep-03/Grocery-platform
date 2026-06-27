from fastapi import FastAPI
from .router import router as inventory_router
from .database import connect_to_mongo, close_mongo_connection

app = FastAPI(title="Grocery Delivery - Inventory Management Service")

# Lifespan events for DB connection
@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

app.include_router(inventory_router)

@app.get("/")
async def root():
    return {"message": "Inventory Management Service is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
