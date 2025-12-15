"""
Performance Comparison Controller
REST API endpoints for performance testing
"""
import logging
from typing import Dict, Any
from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel, Field
from services.performance_service import PerformanceService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/performance", tags=["Performance"])


class CompareRequest(BaseModel):
    """Request model for performance comparison"""
    dataset_size: int = Field(default=100, gt=0, description="Number of items in dataset")
    search_count: int = Field(default=50, gt=0, description="Number of search operations")
    collision_strategy: str = Field(default="chaining", description="Collision strategy")


class StressTestRequest(BaseModel):
    """Request model for stress testing"""
    max_items: int = Field(default=1000, gt=0, description="Maximum number of items")
    collision_strategy: str = Field(default="chaining", description="Collision strategy")


class GenerateDataRequest(BaseModel):
    """Request model for generating test data"""
    count: int = Field(default=100, gt=0, le=10000, description="Number of items to generate")
    key_prefix: str = Field(default="key", description="Prefix for generated keys")


@router.post("/compare", response_model=Dict[str, Any])
async def compare_search_performance(request: CompareRequest = Body(...)):
    """Compare hash table search performance vs linear search"""
    try:
        if request.collision_strategy not in ["chaining", "linear_probing"]:
            raise HTTPException(status_code=400, detail="Invalid collision strategy")

        logger.info(f"Starting performance comparison: dataset_size={request.dataset_size}, searches={request.search_count}")

        results = PerformanceService.compare_search_performance(
            dataset_size=request.dataset_size,
            search_count=request.search_count,
            collision_strategy=request.collision_strategy
        )

        return {
            "success": True,
            "results": results
        }
    except Exception as e:
        logger.error(f"Error in performance comparison: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/stress-test", response_model=Dict[str, Any])
async def stress_test_hash_table(request: StressTestRequest = Body(...)):
    """Stress test hash table with increasing load"""
    try:
        if request.collision_strategy not in ["chaining", "linear_probing"]:
            raise HTTPException(status_code=400, detail="Invalid collision strategy")

        logger.info(f"Starting stress test: max_items={request.max_items}")

        results = PerformanceService.stress_test_hash_table(
            max_items=request.max_items,
            collision_strategy=request.collision_strategy
        )

        return {
            "success": True,
            "results": results
        }
    except Exception as e:
        logger.error(f"Error in stress test: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-data", response_model=Dict[str, Any])
async def generate_test_data(request: GenerateDataRequest = Body(...)):
    """Generate test data for manual testing"""
    try:
        logger.info(f"Generating {request.count} test items")

        data = PerformanceService.generate_test_data(
            count=request.count,
            key_prefix=request.key_prefix
        )

        # Convert to list of dicts for JSON response
        items = [{"key": key, "value": value} for key, value in data]

        return {
            "success": True,
            "count": len(items),
            "items": items
        }
    except Exception as e:
        logger.error(f"Error generating test data: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health", response_model=Dict[str, Any])
async def health_check():
    """Health check endpoint"""
    return {
        "success": True,
        "status": "healthy",
        "message": "Performance service is running"
    }

