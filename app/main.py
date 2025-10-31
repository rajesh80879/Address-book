from fastapi import FastAPI
from fastapi.exceptions import HTTPException as StarletteHTTPException
from .config import settings
from .db import init_db
from .routers import addresses, users 
from .exceptions import http_exception_handler, generic_exception_handler
from .logger import success_logger


def create_app() -> FastAPI:
    """
    Creates and configures the FastAPI application.
    Includes routers, logging, database initialization,
    and custom exception handlers.
    """
    app = FastAPI(
        title=settings.APP_NAME,
        version="1.0.0",
        description="Secure Address Book API with JWT Authentication",
    )

    # Routers
    app.include_router(users.router) 
    app.include_router(addresses.router)  

    # Exception handlers
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

    # Startup event
    @app.on_event("startup")
    def on_startup():
        init_db()
        success_logger.info(" Startup complete — Database initialized and app ready")

    # Health check endpoint
    @app.get("/health", tags=["health"])
    def health():
        return {"status": "ok", "message": "Address Book API is running"}

    return app


# FastAPI app instance
app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
