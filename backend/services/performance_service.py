"""
Performance Comparison Service
Compare hash table search vs linear search
"""
import logging
import time
import random
from typing import List, Dict, Any, Tuple
from services.hash_table_service import HashTableService

logger = logging.getLogger(__name__)


class PerformanceService:
    """Service for performance comparison"""

    @staticmethod
    def linear_search(data: List[Tuple[str, Any]], search_key: str) -> Any:
        """
        Perform linear search on a list of tuples

        Args:
            data: List of (key, value) tuples
            search_key: Key to search for

        Returns:
            Value if found, None otherwise
        """
        for key, value in data:
            if key == search_key:
                return value
        return None

    @staticmethod
    def generate_test_data(count: int, key_prefix: str = "key") -> List[Tuple[str, Any]]:
        """
        Generate test data

        Args:
            count: Number of items to generate
            key_prefix: Prefix for keys

        Returns:
            List of (key, value) tuples
        """
        data = []
        for i in range(count):
            key = f"{key_prefix}_{i}"
            value = {
                "id": i,
                "name": f"Item {i}",
                "data": random.randint(1, 10000)
            }
            data.append((key, value))

        logger.info(f"Generated {count} test items")
        return data

    @staticmethod
    def compare_search_performance(
        dataset_size: int = 100,
        search_count: int = 50,
        collision_strategy: str = "chaining"
    ) -> Dict[str, Any]:
        """
        Compare hash table search vs linear search

        Args:
            dataset_size: Number of items in dataset
            search_count: Number of search operations to perform
            collision_strategy: Hash table collision strategy

        Returns:
            Dictionary with comparison results
        """
        logger.info(f"Starting performance comparison with {dataset_size} items")

        # Generate test data
        test_data = PerformanceService.generate_test_data(dataset_size)

        # Initialize hash table and populate
        ht_service = HashTableService(capacity=dataset_size * 2, collision_strategy=collision_strategy)

        ht_insert_start = time.perf_counter()
        for key, value in test_data:
            ht_service.insert(key, value)
        ht_insert_end = time.perf_counter()
        ht_insert_time = (ht_insert_end - ht_insert_start) * 1000

        # Generate random search keys
        search_keys = random.sample([key for key, _ in test_data], min(search_count, dataset_size))

        # Hash table search
        ht_search_times = []
        ht_search_start = time.perf_counter()
        for key in search_keys:
            start = time.perf_counter()
            ht_service.search(key)
            end = time.perf_counter()
            ht_search_times.append((end - start) * 1000)
        ht_search_end = time.perf_counter()
        total_ht_search_time = (ht_search_end - ht_search_start) * 1000

        # Linear search
        linear_search_times = []
        linear_search_start = time.perf_counter()
        for key in search_keys:
            start = time.perf_counter()
            PerformanceService.linear_search(test_data, key)
            end = time.perf_counter()
            linear_search_times.append((end - start) * 1000)
        linear_search_end = time.perf_counter()
        total_linear_search_time = (linear_search_end - linear_search_start) * 1000

        # Calculate statistics
        avg_ht_search = sum(ht_search_times) / len(ht_search_times) if ht_search_times else 0
        avg_linear_search = sum(linear_search_times) / len(linear_search_times) if linear_search_times else 0

        speedup = avg_linear_search / avg_ht_search if avg_ht_search > 0 else 0

        # Get hash table statistics
        ht_stats = ht_service.get_statistics()

        results = {
            "dataset_size": dataset_size,
            "search_count": search_count,
            "collision_strategy": collision_strategy,
            "hash_table": {
                "insert_time_ms": ht_insert_time,
                "total_search_time_ms": total_ht_search_time,
                "avg_search_time_ms": avg_ht_search,
                "min_search_time_ms": min(ht_search_times) if ht_search_times else 0,
                "max_search_time_ms": max(ht_search_times) if ht_search_times else 0,
                "statistics": ht_stats
            },
            "linear_search": {
                "total_search_time_ms": total_linear_search_time,
                "avg_search_time_ms": avg_linear_search,
                "min_search_time_ms": min(linear_search_times) if linear_search_times else 0,
                "max_search_time_ms": max(linear_search_times) if linear_search_times else 0
            },
            "comparison": {
                "speedup": speedup,
                "time_saved_ms": total_linear_search_time - total_ht_search_time,
                "performance_improvement_percent": ((avg_linear_search - avg_ht_search) / avg_linear_search * 100) if avg_linear_search > 0 else 0
            }
        }

        logger.info(f"Performance comparison complete. Speedup: {speedup:.2f}x")
        return results

    @staticmethod
    def stress_test_hash_table(
        max_items: int = 1000,
        collision_strategy: str = "chaining"
    ) -> Dict[str, Any]:
        """
        Stress test hash table with increasing load

        Args:
            max_items: Maximum number of items to insert
            collision_strategy: Hash table collision strategy

        Returns:
            Dictionary with stress test results
        """
        logger.info(f"Starting hash table stress test with {max_items} items")

        ht_service = HashTableService(capacity=101, collision_strategy=collision_strategy)

        # Insert items and track performance
        insert_times = []
        load_factors = []
        collision_counts = []

        test_data = PerformanceService.generate_test_data(max_items)

        for i, (key, value) in enumerate(test_data, 1):
            result = ht_service.insert(key, value)
            insert_times.append(result["execution_time_ms"])

            if i % 100 == 0:
                stats = ht_service.get_statistics()
                load_factors.append(stats["load_factor"])
                collision_counts.append(stats["collision_count"])

        final_stats = ht_service.get_statistics()

        results = {
            "total_items": max_items,
            "collision_strategy": collision_strategy,
            "avg_insert_time_ms": sum(insert_times) / len(insert_times) if insert_times else 0,
            "max_insert_time_ms": max(insert_times) if insert_times else 0,
            "final_statistics": final_stats,
            "load_factor_progression": load_factors,
            "collision_count_progression": collision_counts
        }

        logger.info(f"Stress test complete. Final load factor: {final_stats['load_factor']:.2f}")
        return results

