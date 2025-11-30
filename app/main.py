from fastapi import FastAPI
from app.controllers.hello_controller import router as hello_router

# 1. Initialize the FastAPI application
app = FastAPI(
    title="Layered Python API",
    version="0.1.0",
    description="A multi-layered (Controller, Service, Repository) REST API."
)

# 2. Include the router from your controller
# The /api/v1 prefix is a common practice for versioning APIs.
app.include_router(hello_router, prefix="/api/v1")

# 3. Add a simple root endpoint for health checks (optional)
@app.get("/", tags=["Health"])
async def root():
    return {"message": "API is running. Access endpoints via /api/v1"}

# Note: In a real app, you would also set up database connections here
# and use them as dependencies in your controllers/services.