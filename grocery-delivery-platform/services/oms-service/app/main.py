from fastapi import FastAPI
from .worker import run_worker
import asyncio
import threading

app = FastAPI(title="Grocery Delivery - Order Management System (OMS)")

@app.on_event("startup")
async def startup_event():
    # Run the Kafka worker in the background
    # Since we are using FastAPI, we can use an async task
    asyncio.create_task(run_worker())

@app.get("/")
async def root():
    return {"message": "OMS Service is running and consuming events"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
