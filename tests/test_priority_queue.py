"""
Unit tests for Priority Queue implementation
"""
import pytest
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from models.priority_queue import PriorityQueue, HeapType


class TestMaxHeap:
    """Test priority queue with max heap"""

    def setup_method(self):
        """Setup test fixtures"""
        self.pq = PriorityQueue(heap_type=HeapType.MAX_HEAP)

    def test_initialization(self):
        """Test priority queue initialization"""
        assert self.pq.heap_type == HeapType.MAX_HEAP
        assert self.pq.size == 0
        assert self.pq.is_empty() == True

    def test_insert_single(self):
        """Test inserting a single item"""
        assert self.pq.insert("Task A", 10) == True
        assert self.pq.size == 1
        assert self.pq.is_empty() == False

    def test_insert_multiple(self):
        """Test inserting multiple items"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        assert self.pq.size == 3

    def test_peek_max(self):
        """Test peeking at max priority item"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        value, priority = self.pq.peek()
        assert value == "Task C"
        assert priority == 15
        assert self.pq.size == 3  # Size unchanged

    def test_extract_max(self):
        """Test extracting max priority item"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        value, priority = self.pq.extract()
        assert value == "Task C"
        assert priority == 15
        assert self.pq.size == 2

    def test_extract_order(self):
        """Test extraction order"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        self.pq.insert("Task D", 12)

        v1, p1 = self.pq.extract()
        v2, p2 = self.pq.extract()
        v3, p3 = self.pq.extract()
        v4, p4 = self.pq.extract()

        assert p1 == 15
        assert p2 == 12
        assert p3 == 10
        assert p4 == 5

    def test_search_existing(self):
        """Test searching for existing value"""
        self.pq.insert("Task A", 10)
        priority = self.pq.search("Task A")
        assert priority == 10

    def test_search_non_existing(self):
        """Test searching for non-existing value"""
        priority = self.pq.search("Nonexistent")
        assert priority is None

    def test_delete_existing(self):
        """Test deleting existing value"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        assert self.pq.delete("Task A") == True
        assert self.pq.size == 1
        assert self.pq.search("Task A") is None

    def test_delete_non_existing(self):
        """Test deleting non-existing value"""
        assert self.pq.delete("Nonexistent") == False

    def test_verify_heap_property(self):
        """Test heap property verification"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        assert self.pq.verify_heap_property() == True

    def test_extract_empty(self):
        """Test extracting from empty queue"""
        result = self.pq.extract()
        assert result is None

    def test_peek_empty(self):
        """Test peeking at empty queue"""
        result = self.pq.peek()
        assert result is None

    def test_clear(self):
        """Test clearing priority queue"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.clear()
        assert self.pq.size == 0
        assert self.pq.is_empty() == True

    def test_get_statistics(self):
        """Test statistics retrieval"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        stats = self.pq.get_statistics()
        assert stats["size"] == 3
        assert stats["heap_type"] == "max_heap"
        assert stats["min_priority"] == 5
        assert stats["max_priority"] == 15


class TestMinHeap:
    """Test priority queue with min heap"""

    def setup_method(self):
        """Setup test fixtures"""
        self.pq = PriorityQueue(heap_type=HeapType.MIN_HEAP)

    def test_initialization(self):
        """Test priority queue initialization"""
        assert self.pq.heap_type == HeapType.MIN_HEAP
        assert self.pq.size == 0

    def test_peek_min(self):
        """Test peeking at min priority item"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        value, priority = self.pq.peek()
        assert value == "Task B"
        assert priority == 5

    def test_extract_min(self):
        """Test extracting min priority item"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        value, priority = self.pq.extract()
        assert value == "Task B"
        assert priority == 5

    def test_extract_order(self):
        """Test extraction order for min heap"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        self.pq.insert("Task D", 12)

        v1, p1 = self.pq.extract()
        v2, p2 = self.pq.extract()
        v3, p3 = self.pq.extract()
        v4, p4 = self.pq.extract()

        assert p1 == 5
        assert p2 == 10
        assert p3 == 12
        assert p4 == 15

    def test_verify_heap_property(self):
        """Test heap property verification for min heap"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        assert self.pq.verify_heap_property() == True

    def test_get_all_items_sorted(self):
        """Test getting all items sorted"""
        self.pq.insert("Task A", 10)
        self.pq.insert("Task B", 5)
        self.pq.insert("Task C", 15)
        sorted_items = self.pq.get_all_items_sorted()
        assert len(sorted_items) == 3
        priorities = [p for _, p in sorted_items]
        assert priorities == [5, 10, 15]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

