from fastapi import FastAPI

from app.routers import videogames_router

print("hello?")

# Set up a FastAPI instance - we'll use this "app" variable to do FastAPI stuff below
app = FastAPI()

# TODO: Global Exception Handler

# Registering routers here
app.include_router(videogames_router.router)

# Generic Sample Endpoint - this is a simple GET
@app.get("/")
async def sample_endpoint():
    return {"greeting":"Hello from FastAPI! This is the backend of our Project Demo"}

