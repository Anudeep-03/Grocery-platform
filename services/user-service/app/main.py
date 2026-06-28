from fastapi import FastAPI
from .router import router as user_router

app = FastAPI(title="Grocery Delivery - User Management Service")

# Include the user router
app.include_router(user_router)

@app.get("/")
async def root():
    return {"message": "User Management Service is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
