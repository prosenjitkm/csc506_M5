"""
Hash Table Service
Business logic layer for hash table operations
"""
import logging
import time
from typing import Any, Dict, List
from models.hash_table import HashTable, CollisionStrategy

logger = logging.getLogger(__name__)


class HashTableService:
    """Service class for hash table operations"""

    def __init__(self, capacity: int = 101, collision_strategy: str = "chaining"):
        """
        Initialize hash table service

        Args:
            capacity: Initial capacity of hash table
            collision_strategy: Collision handling strategy ('chaining' or 'linear_probing')
        """
        strategy = CollisionStrategy.CHAINING if collision_strategy == "chaining" else CollisionStrategy.LINEAR_PROBING
        self.hash_table = HashTable(capacity=capacity, collision_strategy=strategy)
        logger.info(f"HashTableService initialized with capacity={capacity}, strategy={collision_strategy}")

    def insert(self, key: Any, value: Any) -> Dict[str, Any]:
        """
        Insert a key-value pair

        Args:
            key: The key
            value: The value

        Returns:
            Dictionary with insertion results
        """
        start_time = time.perf_counter()
        success = self.hash_table.insert(key, value)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # Convert to milliseconds

        return {
            "success": success,
            "message": f"Successfully inserted key '{key}'" if success else f"Failed to insert key '{key}'",
            "execution_time_ms": execution_time
        }

    def search(self, key: Any) -> Dict[str, Any]:
        """
        Search for a key

        Args:
            key: The key to search for

        Returns:
            Dictionary with search results
        """
        start_time = time.perf_counter()
        value = self.hash_table.search(key)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        return {
            "found": value is not None,
            "key": key,
            "value": value,
            "message": f"Key '{key}' found" if value is not None else f"Key '{key}' not found",
            "execution_time_ms": execution_time
        }

    def delete(self, key: Any) -> Dict[str, Any]:
        """
        Delete a key-value pair

        Args:
            key: The key to delete

        Returns:
            Dictionary with deletion results
        """
        start_time = time.perf_counter()
        success = self.hash_table.delete(key)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        return {
            "success": success,
            "message": f"Successfully deleted key '{key}'" if success else f"Key '{key}' not found",
            "execution_time_ms": execution_time
        }

    def get_all_items(self) -> List[Dict[str, Any]]:
        """
        Get all items in the hash table

        Returns:
            List of key-value pairs
        """
        items = self.hash_table.get_all_items()
        return [{"key": key, "value": value} for key, value in items]

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get hash table statistics

        Returns:
            Dictionary with statistics
        """
        return self.hash_table.get_statistics()

    def clear(self) -> Dict[str, Any]:
        """
        Clear all items from hash table

        Returns:
            Dictionary with result
        """
        self.hash_table.clear()
        return {
            "success": True,
            "message": "Hash table cleared successfully"
        }

    def bulk_insert(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Insert multiple items

        Args:
            items: List of dictionaries with 'key' and 'value'

        Returns:
            Dictionary with bulk insertion results
        """
        start_time = time.perf_counter()
        success_count = 0
        failed_items = []

        for item in items:
            key = item.get("key")
            value = item.get("value")
            if key is None:
                failed_items.append({"item": item, "reason": "Missing key"})
                continue

            if self.hash_table.insert(key, value):
                success_count += 1
            else:
                failed_items.append({"key": key, "reason": "Insert failed"})

        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000

        return {
            "success": len(failed_items) == 0,
            "total_items": len(items),
            "success_count": success_count,
            "failed_count": len(failed_items),
            "failed_items": failed_items,
            "execution_time_ms": execution_time,
            "message": f"Inserted {success_count} out of {len(items)} items"
        }

    # Alias for backwards compatibility
    def insert_bulk(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Alias for bulk_insert"""
        return self.bulk_insert(items)

