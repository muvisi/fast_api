

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

# Import your routers
from app.api import files, users, ai, travel

# ===============================
# Setup Logging
# ===============================
logger = logging.getLogger("fastapi_app")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

# ===============================
# Initialize App
# ===============================
app = FastAPI(title="FastAPI Skeleton App", version="1.0.0")

# Include Routers
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(files.router, prefix="/files", tags=["Files"])
app.include_router(ai.router, prefix="/ai", tags=["AI"])
app.include_router(travel.router, prefix="/travel", tags=["Travel"])

# ===============================
# Exception Handlers
# ===============================

# 1. Handle Pydantic Validation Errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0] if exc.errors() else {}
    error_field = first_error.get("loc", ["field"])[-1]
    error_msg = first_error.get("msg", "Invalid input")
    
    logger.warning(f"Validation error on {request.url}: {error_field} - {error_msg}")
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"status": False, "error": f"{error_field}: {error_msg}"},
    )

# 2. Handle standard HTTP Exceptions
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    logger.warning(f"HTTP exception on {request.url}: {exc.detail}")
    
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": False, "error": str(exc.detail)},
    )

# 3. Catch-all for unexpected exceptions
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception on {request.url}", exc_info=exc)
    
    return JSONResponse(
        status_code=500,
        content={"status": False, "error": "An internal server error occurred"},
    )

# ===============================
# Root / Healthcheck Endpoint
# ===============================
@app.get("/", tags=["Health"])
async def root():
    return {"status": True, "message": "FastAPI Skeleton App is running!"}