from fastapi import FastAPI
from .router import router as order_router

app = FastAPI(title="Grocery Delivery - Order Service")

app.include_router(order_router)

@app.get("/")
async def root():
    return {"message": "Order Service is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
