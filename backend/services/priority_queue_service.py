"""
Priority Queue Service
Business logic for priority queue operations
"""
import logging
import time
from typing import Any, Optional, List, Dict, Tuple
from models.priority_queue import PriorityQueue, HeapType

logger = logging.getLogger(__name__)


class PriorityQueueService:
    """Service class for priority queue operations"""

    def __init__(self, heap_type: str = "max_heap"):
        """
        Initialize priority queue service

        Args:
            heap_type: "min_heap" or "max_heap"
        """
        h_type = HeapType.MIN_HEAP if heap_type == "min_heap" else HeapType.MAX_HEAP
        self.priority_queue = PriorityQueue(heap_type=h_type)
        logger.info(f"PriorityQueueService initialized with heap_type={heap_type}")

    def insert(self, value: Any, priority: float) -> Dict[str, Any]:
        """
        Insert an item with priority

        Returns:
            Dictionary with success status and message
        """
        start_time = time.perf_counter()
        success = self.priority_queue.insert(value, priority)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        return {
            "success": success,
            "message": f"Successfully inserted value '{value}' with priority {priority}" if success else "Failed to insert",
            "execution_time_ms": execution_time
        }

    def bulk_insert(self, items: List[Tuple[Any, float]]) -> Dict[str, Any]:
        """
        Insert multiple items with priorities

        Args:
            items: List of (value, priority) tuples

        Returns:
            Dictionary with results
        """
        start_time = time.perf_counter()
        success_count = 0
        failed_items = []

        for value, priority in items:
            if self.priority_queue.insert(value, priority):
                success_count += 1
            else:
                failed_items.append(value)

        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000

        return {
            "success": len(failed_items) == 0,
            "total_items": len(items),
            "success_count": success_count,
            "failed_count": len(failed_items),
            "failed_items": failed_items,
            "execution_time_ms": execution_time
        }

    def extract(self) -> Dict[str, Any]:
        """
        Extract the highest priority item

        Returns:
            Dictionary with extraction results
        """
        start_time = time.perf_counter()
        result = self.priority_queue.extract()
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        if result:
            value, priority = result
            return {
                "success": True,
                "value": value,
                "priority": priority,
                "message": f"Extracted value '{value}' with priority {priority}",
                "execution_time_ms": execution_time
            }
        else:
            return {
                "success": False,
                "message": "Priority queue is empty",
                "execution_time_ms": execution_time
            }

    def peek(self) -> Dict[str, Any]:
        """
        Peek at the highest priority item

        Returns:
            Dictionary with peek results
        """
        start_time = time.perf_counter()
        result = self.priority_queue.peek()
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        if result:
            value, priority = result
            return {
                "success": True,
                "value": value,
                "priority": priority,
                "message": f"Top item: value '{value}' with priority {priority}",
                "execution_time_ms": execution_time
            }
        else:
            return {
                "success": False,
                "message": "Priority queue is empty",
                "execution_time_ms": execution_time
            }

    def search(self, value: Any) -> Dict[str, Any]:
        """
        Search for a value

        Returns:
            Dictionary with search results
        """
        start_time = time.perf_counter()
        priority = self.priority_queue.search(value)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        return {
            "success": priority is not None,
            "value": value,
            "priority": priority,
            "message": f"Found value '{value}' with priority {priority}" if priority is not None else f"Value '{value}' not found",
            "execution_time_ms": execution_time
        }

    def delete(self, value: Any) -> Dict[str, Any]:
        """
        Delete a specific value

        Returns:
            Dictionary with deletion results
        """
        start_time = time.perf_counter()
        success = self.priority_queue.delete(value)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        return {
            "success": success,
            "message": f"Successfully deleted value '{value}'" if success else f"Value '{value}' not found",
            "execution_time_ms": execution_time
        }

    def get_statistics(self) -> Dict[str, Any]:
        """Get priority queue statistics"""
        return self.priority_queue.get_statistics()

    def get_all_items(self) -> List[Dict[str, Any]]:
        """Get all items in the priority queue"""
        items = self.priority_queue.get_all_items()
        return [{"value": value, "priority": priority} for value, priority in items]

    def get_all_items_sorted(self) -> List[Dict[str, Any]]:
        """Get all items sorted by priority"""
        items = self.priority_queue.get_all_items_sorted()
        return [{"value": value, "priority": priority} for value, priority in items]

    def clear(self) -> Dict[str, Any]:
        """Clear all items from priority queue"""
        self.priority_queue.clear()
        return {
            "success": True,
            "message": "Priority queue cleared successfully"
        }

    def verify_heap_property(self) -> Dict[str, Any]:
        """Verify heap property (for testing)"""
        is_valid = self.priority_queue.verify_heap_property()
        return {
            "is_valid": is_valid,
            "message": "Heap property is valid" if is_valid else "Heap property is INVALID"
        }

