from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from pydantic import ValidationError

# Handle HTTPException globally
def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
            "path": str(request.url)
        },
    )

# Handle Validation errors globally (Pydantic)
def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": exc.errors(),
            "message": "Input validation failed"
        },
    )
