from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from routes.query import router as query_router
from routes.health import router as health_router
from core.logger import logger
from core.exceptions import APIException


app = FastAPI(
    title="RecommendMe API",
    version="1.0",
    description="AI-powered product recommendation system"
)


# ----------------------------
# Enable CORS
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------------------
# API Routes
# ----------------------------
app.include_router(query_router, prefix="/v1")
app.include_router(health_router, prefix="/v1")


# ----------------------------
# Startup Event
# ----------------------------
@app.on_event("startup")
async def startup_event():
    logger.info("RecommendMe Backend Started")


# ----------------------------
# Request Logging Middleware
# ----------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):

    logger.info(f"Incoming Request | {request.method} {request.url}")

    try:
        response = await call_next(request)
    except Exception as e:
        logger.error(f"Request processing failed: {e}")
        raise

    logger.info(f"Response Status | {response.status_code}")

    return response


# ----------------------------
# APIException Handler
# ----------------------------
@app.exception_handler(APIException)
async def api_exception_handler(request: Request, exc: APIException):

    logger.error(f"API Error | {exc.code} | {exc.message}")

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error_code": exc.code,
            "error_message": exc.message
        }
    )


# ----------------------------
# Global Error Handler
# ----------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    logger.error(f"Unhandled error | {str(exc)}")

    return JSONResponse(
        status_code=500,
        content={
            "error_code": "INTERNAL_SERVER_ERROR",
            "error_message": "Something went wrong"
        }
    )


# ----------------------------
# Root Endpoint
# ----------------------------
@app.get("/")
def home():

    logger.info("Home endpoint called")

    return {
        "message": "RecommendMe Backend Running",
        "version": "1.0",
        "status": "healthy"
    }