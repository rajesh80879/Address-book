from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from .logger import error_logger


def not_found(detail: str = "Resource not found"):
    return HTTPException(status_code=404, detail=detail)


async def http_exception_handler(request: Request, exc: HTTPException):
    error_logger.error(
        f"HTTPException {exc.status_code}: {exc.detail} at {request.url.path}"
    )
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def generic_exception_handler(request: Request, exc: Exception):
    error_logger.exception(f"Unhandled error at {request.url.path}: {exc}")
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})
