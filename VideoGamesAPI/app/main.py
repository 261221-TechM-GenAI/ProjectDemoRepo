from fastapi import FastAPI
from starlette.responses import JSONResponse

from app.routers import videogames_router

print("hello?")

# Set up a FastAPI instance - we'll use this "app" variable to do FastAPI stuff below
app = FastAPI()

# Registering routers here
app.include_router(videogames_router.router)

# Generic Sample Endpoint - this is a simple GET
@app.get("/")
async def sample_endpoint():
    return {"greeting":"Hello from FastAPI! This is the backend of our Project Demo"}

# Global Exception Handler -
# Why clutter your code with Exception Handling logic? Just do it all here
@app.exception_handler(Exception)
async def global_exception_handler(request, exc:Exception):
    return JSONResponse(
        status_code=400,
        content={"error_message": str(exc)}
    )