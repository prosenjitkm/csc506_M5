"""
Priority Queue Controller
REST API endpoints for priority queue operations
"""
import logging
from typing import Dict, Any
from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel, Field
from services.priority_queue_service import PriorityQueueService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/priorityqueue", tags=["Priority Queue"])

# Global priority queue service instance
pq_service: PriorityQueueService = None


class InitRequest(BaseModel):
    """Request model for initialization"""
    heap_type: str = Field(default="max_heap", description="Heap type: 'min_heap' or 'max_heap'")


class InsertRequest(BaseModel):
    """Request model for insert operation"""
    value: Any = Field(..., description="Value to insert")
    priority: float = Field(..., description="Priority of the item")


class BulkInsertRequest(BaseModel):
    """Request model for bulk insert operation"""
    items: list = Field(..., description="List of {value, priority} objects")


class SearchRequest(BaseModel):
    """Request model for search operation"""
    value: Any = Field(..., description="Value to search for")


class DeleteRequest(BaseModel):
    """Request model for delete operation"""
    value: Any = Field(..., description="Value to delete")


@router.post("/init", response_model=Dict[str, Any])
async def initialize_priority_queue(request: InitRequest = Body(...)):
    """Initialize or reinitialize the priority queue"""
    global pq_service

    try:
        if request.heap_type not in ["min_heap", "max_heap"]:
            raise HTTPException(status_code=400, detail="Invalid heap type")

        pq_service = PriorityQueueService(heap_type=request.heap_type)

        logger.info(f"Priority queue initialized: heap_type={request.heap_type}")

        return {
            "success": True,
            "message": "Priority queue initialized successfully",
            "heap_type": request.heap_type
        }
    except Exception as e:
        logger.error(f"Error initializing priority queue: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/insert", response_model=Dict[str, Any])
async def insert_item(request: InsertRequest = Body(...)):
    """Insert an item with priority into the priority queue"""
    global pq_service

    if pq_service is None:
        pq_service = PriorityQueueService()

    try:
        result = pq_service.insert(request.value, request.priority)
        logger.info(f"Insert operation: value={request.value}, priority={request.priority}, success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error inserting item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk-insert", response_model=Dict[str, Any])
async def bulk_insert_items(request: BulkInsertRequest = Body(...)):
    """Insert multiple items with priorities"""
    global pq_service

    if pq_service is None:
        pq_service = PriorityQueueService()

    try:
        # Convert list of dicts to list of tuples
        items = [(item["value"], item["priority"]) for item in request.items]
        result = pq_service.bulk_insert(items)
        logger.info(f"Bulk insert: {result['success_count']}/{result['total_items']} items inserted")
        return result
    except Exception as e:
        logger.error(f"Error in bulk insert: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/extract", response_model=Dict[str, Any])
async def extract_item():
    """Extract the highest priority item from the priority queue"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.extract()
        logger.info(f"Extract operation: success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error extracting item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/peek", response_model=Dict[str, Any])
async def peek_item():
    """Peek at the highest priority item without removing it"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.peek()
        logger.info(f"Peek operation: success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error peeking item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search", response_model=Dict[str, Any])
async def search_item(request: SearchRequest = Body(...)):
    """Search for a value in the priority queue"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.search(request.value)
        logger.info(f"Search operation: value={request.value}, found={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error searching item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/delete", response_model=Dict[str, Any])
async def delete_item(request: DeleteRequest = Body(...)):
    """Delete a specific value from the priority queue"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.delete(request.value)
        logger.info(f"Delete operation: value={request.value}, success={result['success']}")
        return result
    except Exception as e:
        logger.error(f"Error deleting item: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/statistics", response_model=Dict[str, Any])
async def get_statistics():
    """Get priority queue statistics"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        stats = pq_service.get_statistics()
        logger.info("Retrieved priority queue statistics")
        return {
            "success": True,
            "statistics": stats
        }
    except Exception as e:
        logger.error(f"Error getting statistics: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/items", response_model=Dict[str, Any])
async def get_all_items():
    """Get all items in the priority queue (not in priority order)"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        items = pq_service.get_all_items()
        logger.info(f"Retrieved {len(items)} items from priority queue")
        return {
            "success": True,
            "count": len(items),
            "items": items
        }
    except Exception as e:
        logger.error(f"Error getting items: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/items-sorted", response_model=Dict[str, Any])
async def get_all_items_sorted():
    """Get all items in priority order"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        items = pq_service.get_all_items_sorted()
        logger.info(f"Retrieved {len(items)} items (sorted) from priority queue")
        return {
            "success": True,
            "count": len(items),
            "items": items
        }
    except Exception as e:
        logger.error(f"Error getting sorted items: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear", response_model=Dict[str, Any])
async def clear_priority_queue():
    """Clear all items from the priority queue"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.clear()
        logger.info("Priority queue cleared")
        return result
    except Exception as e:
        logger.error(f"Error clearing priority queue: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/verify", response_model=Dict[str, Any])
async def verify_heap_property():
    """Verify that the heap property is maintained"""
    global pq_service

    if pq_service is None:
        raise HTTPException(status_code=400, detail="Priority queue not initialized")

    try:
        result = pq_service.verify_heap_property()
        logger.info(f"Heap verification: {result['is_valid']}")
        return {
            "success": True,
            **result
        }
    except Exception as e:
        logger.error(f"Error verifying heap: {e}")
        raise HTTPException(status_code=500, detail=str(e))

