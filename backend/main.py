"""
Main FastAPI Application
Entry point for the REST API server
"""
import sys
from pathlib import Path
from contextlib import asynccontextmanager

# Add backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import logging

from config.logging_config import setup_logging
from controllers import hash_table_router, priority_queue_router, performance_router

# Setup logging
setup_logging(log_level="INFO")
logger = logging.getLogger(__name__)


# Lifespan context manager for startup and shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events"""
    # Startup
    logger.info("=" * 80)
    logger.info("Data Structures API Starting...")
    logger.info("=" * 80)
    logger.info("Available endpoints:")
    logger.info("  - Hash Table API: /api/hashtable/*")
    logger.info("  - Priority Queue API: /api/priorityqueue/*")
    logger.info("  - Performance API: /api/performance/*")
    logger.info("  - API Documentation: /api/docs")
    logger.info("  - Frontend: /")
    logger.info("=" * 80)

    yield  # Application runs here

    # Shutdown
    logger.info("Data Structures API Shutting down...")

# Create FastAPI application
app = FastAPI(
    title="Data Structures API",
    description="REST API for Hash Table and Priority Queue implementations",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(hash_table_router)
app.include_router(priority_queue_router)
app.include_router(performance_router)

# Mount static files (frontend)
frontend_dir = backend_dir.parent / "frontend"
if frontend_dir.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_dir)), name="static")

    @app.get("/")
    async def serve_frontend():
        """Serve the frontend HTML"""
        index_file = frontend_dir / "index.html"
        if index_file.exists():
            return FileResponse(str(index_file))
        return {"message": "Frontend not found"}
else:
    @app.get("/")
    async def root():
        """Root endpoint"""
        return {
            "message": "Data Structures API",
            "version": "1.0.0",
            "docs": "/api/docs"
        }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "API is running"
    }



if __name__ == "__main__":
    import uvicorn

    logger.info("Starting server on http://localhost:8000")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

