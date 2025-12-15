"""
Hash Table Controller
REST API endpoints for hash table operations
"""
import logging
from typing import Dict, Any
from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel, Field
from services.hash_table_service import HashTableService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/hashtable", tags=["Hash Table"])

# Global hash table service instance
ht_service: HashTableService = None


class InitRequest(BaseModel):
    """Request model for initialization"""
    capacity: int = Field(default=101, gt=0, description="Hash table capacity")
    collision_strategy: str = Field(default="chaining", description="Collision strategy: 'chaining' or 'linear_probing'")


class InsertRequest(BaseModel):
    """Request model for insert operation"""
    key: str = Field(..., description="Key to insert")
    value: Any = Field(..., description="Value to insert")


class BulkInsertRequest(BaseModel):
    """Request model for bulk insert operation"""
    items: list = Field(..., description="List of {key, value} objects")


class SearchRequest(BaseModel):
    """Request model for search operation"""
    key: str = Field(..., description="Key to search for")


class DeleteRequest(BaseModel):
    """Request model for delete operation"""
    key: str = Field(..., description="Key to delete")


@router.post("/init", response_model=Dict[str, Any])
async def initialize_hash_table(request: InitRequest = Body(...)):
    """Initialize or reinitialize the hash table"""
    global ht_service

    try:
        if request.collision_strategy not in ["chaining", "linear_probing"]:
            raise HTTPException(status_code=400, detail="Invalid collision strategy")

        ht_service = HashTableService(
            capacity=request.capacity,
            collision_strategy=request.collision_strategy
        )

        logger.info(f"Hash table initialized: capacity={request.capacity}, strategy={request.collision_strategy}")

        return {
            "success": True,
            "message": "Hash table initialized successfully",
            "capacity": request.capacity,
            "collision_strategy": request.collision_strategy
        }
    except Exception as e:
        logger.error(f"Error initializing hash table: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/insert", response_model=Dict[str, Any])
async def insert_item(request: InsertRequest = Body(...)):
    """Insert a key-value pair into the hash table"""
    global ht_service

    if ht_service is None:
        ht_service = HashTableService()

    try:
        result = ht_service.insert(request.key, request.value)
        logger.info(f"Insert operation: key={request.key}, success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error inserting item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk-insert", response_model=Dict[str, Any])
async def bulk_insert_items(request: BulkInsertRequest = Body(...)):
    """Insert multiple key-value pairs"""
    global ht_service

    if ht_service is None:
        ht_service = HashTableService()

    try:
        # Convert list of dicts to list of tuples
        items = [(item["key"], item["value"]) for item in request.items]
        result = ht_service.bulk_insert(items)
        logger.info(f"Bulk insert: {result['success_count']}/{result['total_items']} items inserted")
        return result
    except Exception as e:
        logger.error(f"Error in bulk insert: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search", response_model=Dict[str, Any])
async def search_item(request: SearchRequest = Body(...)):
    """Search for a key in the hash table"""
    global ht_service

    if ht_service is None:
        raise HTTPException(status_code=400, detail="Hash table not initialized")

    try:
        result = ht_service.search(request.key)
        logger.info(f"Search operation: key={request.key}, found={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error searching item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/delete", response_model=Dict[str, Any])
async def delete_item(request: DeleteRequest = Body(...)):
    """Delete a key from the hash table"""
    global ht_service

    if ht_service is None:
        raise HTTPException(status_code=400, detail="Hash table not initialized")

    try:
        result = ht_service.delete(request.key)
        logger.info(f"Delete operation: key={request.key}, success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error deleting item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/statistics", response_model=Dict[str, Any])
async def get_statistics():
    """Get hash table statistics"""
    global ht_service

    if ht_service is None:
        raise HTTPException(status_code=400, detail="Hash table not initialized")

    try:
        stats = ht_service.get_statistics()
        logger.info("Retrieved hash table statistics")
        return {
            "success": True,
            "statistics": stats
        }
    except Exception as e:
        logger.error(f"Error getting statistics: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/items", response_model=Dict[str, Any])
async def get_all_items():
    """Get all items in the hash table"""
    global ht_service

    if ht_service is None:
        raise HTTPException(status_code=400, detail="Hash table not initialized")

    try:
        items = ht_service.get_all_items()
        logger.info(f"Retrieved {len(items)} items from hash table")
        return {
            "success": True,
            "count": len(items),
            "items": items
        }
    except Exception as e:
        logger.error(f"Error getting items: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear", response_model=Dict[str, Any])
async def clear_hash_table():
    """Clear all items from the hash table"""
    global ht_service

    if ht_service is None:
        raise HTTPException(status_code=400, detail="Hash table not initialized")

    try:
        result = ht_service.clear()
        logger.info("Hash table cleared")
        return result
    except Exception as e:
        logger.error(f"Error clearing hash table: {e}")
        raise HTTPException(status_code=500, detail=str(e))

