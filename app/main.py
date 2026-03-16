from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.middleware.cors import CORSMiddleware
import logging

# Import routers
from app.api import files, users, ai, travel

# ===============================
# Logging
# ===============================
logger = logging.getLogger("fastapi_app")
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

# ===============================
# Initialize FastAPI
# ===============================
app = FastAPI(
    title="PAWA AI API",
    description="""
AI-powered travel advisory and automation API by Samuel Mwangangi.

Features:
- AI Responses
- Travel advisory information
- File management
- User management
-SMTP is disabled in digital ocean for verifying emails-no emails verification.
""",
    version="1.0.0",
    contact={
        "name": "Samtech Technologies",
        "url": "https://herilinktech.com",
        "email": "mwangangimuvisi@gmail.con",
    },
    docs_url="/docs",       # Swagger UI
    redoc_url="/redoc",     # Alternative docs
    openapi_url="/openapi.json"
)


origins = [
    "http://localhost:3000",
    "https://pawaapi.herilinktech.com",
    "https://pawait-ai-zsrd.vercel.app",
    "https://pawait.herilinktech.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# Include Routers
# ===============================
app.include_router(users.router, prefix="/v1/users", tags=["Users"])
app.include_router(files.router, prefix="/v1/files", tags=["Files"])
app.include_router(ai.router, prefix="/v1/ai", tags=["AI"])
app.include_router(travel.router, prefix="/v1/travel", tags=["Travel"])

# ===============================
# Exception Handlers
# ===============================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0] if exc.errors() else {}
    error_field = first_error.get("loc", ["field"])[-1]
    error_msg = first_error.get("msg", "Invalid input")

    logger.warning(f"Validation error on {request.url}: {error_field} - {error_msg}")

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "status": False,
            "error": f"{error_field}: {error_msg}"
        },
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):

    logger.warning(f"HTTP exception on {request.url}: {exc.detail}")

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": False,
            "error": str(exc.detail)
        },
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    logger.error(f"Unhandled exception on {request.url}", exc_info=exc)

    return JSONResponse(
        status_code=500,
        content={
            "status": False,
            "error": "Internal server error"
        },
    )


# ===============================
# Root / Health Check
# ===============================

@app.get("/", tags=["Health"])
async def root():
    return {
        "status": True,
        "message": "PAWA AI API is running"
    }