from fastapi import FastAPI
from .worker import run_worker
import asyncio

app = FastAPI(title="Grocery Delivery - Invoice Service")

@app.on_event("startup")
async def startup_event():
    # Run the invoice generator worker in the background
    asyncio.create_task(run_worker())

@app.get("/")
async def root():
    return {"message": "Invoice Service is running and generating bills"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
