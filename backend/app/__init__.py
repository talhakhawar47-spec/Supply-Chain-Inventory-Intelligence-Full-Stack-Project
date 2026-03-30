"""FastAPI app factory and module registration."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.settings import settings
from app.config.database import engine, Base
from app.routes import auth_routes, user_routes, product_routes, supplier_routes, order_routes, log_routes, dashboard_routes


def create_app() -> FastAPI:
    """Application factory for runtime and tests."""
    
    # Initialize FastAPI application
    app = FastAPI(
        title="Smart Supply Chain & Inventory Intelligence API",
        version="0.0.1",
        docs_url="/docs",
        redoc_url="/redoc"
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API Routers
    app.include_router(auth_routes.router)
    app.include_router(user_routes.router)
    app.include_router(product_routes.router)
    app.include_router(supplier_routes.router)
    app.include_router(order_routes.router)
    app.include_router(log_routes.router)
    app.include_router(dashboard_routes.router)

    # Health check endpoint
    @app.get("/health", tags=["Health"])
    def health_check():
        """Container health endpoint for orchestrators."""
        return {"status": "ok"}

    return app

# Expose global app object for Uvicorn
app = create_app()
