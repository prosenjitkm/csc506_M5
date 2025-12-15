"""
Priority Queue Implementation using Binary Heap
Supports both max heap and min heap configurations
"""
import logging
from typing import Any, Optional, List, Tuple
from enum import Enum

logger = logging.getLogger(__name__)


class HeapType(Enum):
    """Enumeration for heap types"""
    MAX_HEAP = "max_heap"
    MIN_HEAP = "min_heap"


class PriorityQueue:
    """
    Priority Queue implementation using binary heap

    Attributes:
        heap_type: Type of heap (MAX or MIN)
        heap: List storing heap elements as (value, priority) tuples
        size: Current number of elements
    """

    def __init__(self, heap_type: HeapType = HeapType.MAX_HEAP):
        """
        Initialize priority queue

        Args:
            heap_type: Type of heap (MAX_HEAP or MIN_HEAP)
        """
        self.heap_type = heap_type
        self.heap: List[Tuple[Any, int]] = []
        self.size = 0

        logger.info(f"PriorityQueue initialized with heap_type={heap_type.value}")

    def _parent(self, index: int) -> int:
        """Get parent index"""
        return (index - 1) // 2

    def _left_child(self, index: int) -> int:
        """Get left child index"""
        return 2 * index + 1

    def _right_child(self, index: int) -> int:
        """Get right child index"""
        return 2 * index + 2

    def _compare(self, priority1: int, priority2: int) -> bool:
        """
        Compare two priorities based on heap type

        Args:
            priority1: First priority
            priority2: Second priority

        Returns:
            True if priority1 has higher priority than priority2
        """
        if self.heap_type == HeapType.MAX_HEAP:
            return priority1 > priority2
        else:
            return priority1 < priority2

    def _swap(self, i: int, j: int):
        """Swap two elements in the heap"""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, index: int):
        """
        Restore heap property by moving element up

        Args:
            index: Index of element to heapify up
        """
        while index > 0:
            parent_idx = self._parent(index)
            if self._compare(self.heap[index][1], self.heap[parent_idx][1]):
                self._swap(index, parent_idx)
                index = parent_idx
            else:
                break

    def _heapify_down(self, index: int):
        """
        Restore heap property by moving element down

        Args:
            index: Index of element to heapify down
        """
        while True:
            priority_idx = index
            left_idx = self._left_child(index)
            right_idx = self._right_child(index)

            # Check if left child has higher priority
            if left_idx < self.size and self._compare(self.heap[left_idx][1], self.heap[priority_idx][1]):
                priority_idx = left_idx

            # Check if right child has higher priority
            if right_idx < self.size and self._compare(self.heap[right_idx][1], self.heap[priority_idx][1]):
                priority_idx = right_idx

            # If priority_idx changed, swap and continue
            if priority_idx != index:
                self._swap(index, priority_idx)
                index = priority_idx
            else:
                break

    def insert(self, value: Any, priority: int) -> bool:
        """
        Insert an element with given priority

        Args:
            value: The value to insert
            priority: Priority of the value

        Returns:
            True if insertion successful
        """
        self.heap.append((value, priority))
        self.size += 1
        self._heapify_up(self.size - 1)

        logger.debug(f"Inserted value '{value}' with priority {priority}")
        return True

    def extract(self) -> Optional[Tuple[Any, int]]:
        """
        Extract and return the highest priority element

        Returns:
            Tuple of (value, priority) or None if empty
        """
        if self.is_empty():
            logger.warning("Cannot extract from empty priority queue")
            return None

        # Get root element (highest priority)
        result = self.heap[0]

        # Move last element to root
        self.heap[0] = self.heap[self.size - 1]
        self.heap.pop()
        self.size -= 1

        # Restore heap property if heap is not empty
        if self.size > 0:
            self._heapify_down(0)

        logger.debug(f"Extracted value '{result[0]}' with priority {result[1]}")
        return result

    def peek(self) -> Optional[Tuple[Any, int]]:
        """
        Return the highest priority element without removing it

        Returns:
            Tuple of (value, priority) or None if empty
        """
        if self.is_empty():
            logger.warning("Cannot peek into empty priority queue")
            return None

        return self.heap[0]

    def is_empty(self) -> bool:
        """
        Check if priority queue is empty

        Returns:
            True if empty, False otherwise
        """
        return self.size == 0

    def clear(self):
        """Clear all elements from the priority queue"""
        self.heap.clear()
        self.size = 0
        logger.debug("Priority queue cleared")

    def get_all_items(self) -> List[Tuple[Any, int]]:
        """
        Get all items in the priority queue (not in priority order)

        Returns:
            List of (value, priority) tuples
        """
        return self.heap.copy()

    def search(self, value: Any) -> Optional[int]:
        """
        Search for a value in the priority queue and return its priority

        Args:
            value: The value to search for

        Returns:
            Priority of the value or None if not found
        """
        for item_value, priority in self.heap:
            if item_value == value:
                logger.debug(f"Found value '{value}' with priority {priority}")
                return priority

        logger.debug(f"Value '{value}' not found in priority queue")
        return None

    def delete(self, value: Any) -> bool:
        """
        Delete a value from the priority queue

        Args:
            value: The value to delete

        Returns:
            True if deletion successful, False if value not found
        """
        # Find the value in the heap
        for i in range(self.size):
            if self.heap[i][0] == value:
                # Replace with last element
                self.heap[i] = self.heap[self.size - 1]
                self.heap.pop()
                self.size -= 1

                # Restore heap property if heap is not empty
                if self.size > 0 and i < self.size:
                    # Try heapifying up first, then down
                    parent_idx = self._parent(i)
                    if i > 0 and self._compare(self.heap[i][1], self.heap[parent_idx][1]):
                        self._heapify_up(i)
                    else:
                        self._heapify_down(i)

                logger.debug(f"Deleted value '{value}' from priority queue")
                return True

        logger.warning(f"Value '{value}' not found for deletion")
        return False

    def verify_heap_property(self) -> bool:
        """
        Verify that the heap property is maintained

        Returns:
            True if heap property is valid, False otherwise
        """
        for i in range(self.size):
            left_idx = self._left_child(i)
            right_idx = self._right_child(i)

            # Check left child
            if left_idx < self.size:
                if self._compare(self.heap[left_idx][1], self.heap[i][1]):
                    logger.warning(f"Heap property violated at index {i} with left child {left_idx}")
                    return False

            # Check right child
            if right_idx < self.size:
                if self._compare(self.heap[right_idx][1], self.heap[i][1]):
                    logger.warning(f"Heap property violated at index {i} with right child {right_idx}")
                    return False

        logger.debug("Heap property verified successfully")
        return True

    def get_all_items_sorted(self) -> List[Tuple[Any, int]]:
        """
        Get all items sorted by priority (highest/lowest first depending on heap type)

        Returns:
            List of (value, priority) tuples sorted by priority
        """
        # Create a copy of the heap to avoid modifying the original
        temp_heap = self.heap.copy()
        temp_size = self.size
        result = []

        # Extract all elements to get them in sorted order
        while temp_size > 0:
            result.append(temp_heap[0])

            # Move last element to root
            temp_heap[0] = temp_heap[temp_size - 1]
            temp_heap.pop()
            temp_size -= 1

            # Restore heap property
            if temp_size > 0:
                index = 0
                while True:
                    priority_idx = index
                    left_idx = 2 * index + 1
                    right_idx = 2 * index + 2

                    if left_idx < temp_size and self._compare(temp_heap[left_idx][1], temp_heap[priority_idx][1]):
                        priority_idx = left_idx

                    if right_idx < temp_size and self._compare(temp_heap[right_idx][1], temp_heap[priority_idx][1]):
                        priority_idx = right_idx

                    if priority_idx != index:
                        temp_heap[index], temp_heap[priority_idx] = temp_heap[priority_idx], temp_heap[index]
                        index = priority_idx
                    else:
                        break

        logger.debug(f"Retrieved {len(result)} items in sorted order")
        return result

    def build_heap(self, items: List[Tuple[Any, int]]):
        """
        Build heap from a list of (value, priority) tuples

        Args:
            items: List of (value, priority) tuples
        """
        self.heap = items.copy()
        self.size = len(items)

        # Heapify from last non-leaf node to root
        for i in range(self.size // 2 - 1, -1, -1):
            self._heapify_down(i)

        logger.debug(f"Built heap from {self.size} items")

    def update_priority(self, value: Any, new_priority: int) -> bool:
        """
        Update the priority of an existing value

        Args:
            value: The value to update
            new_priority: New priority

        Returns:
            True if update successful, False if value not found
        """
        # Find the value in the heap
        for i in range(self.size):
            if self.heap[i][0] == value:
                old_priority = self.heap[i][1]
                self.heap[i] = (value, new_priority)

                # Determine whether to heapify up or down
                if self._compare(new_priority, old_priority):
                    self._heapify_up(i)
                else:
                    self._heapify_down(i)

                logger.debug(f"Updated priority for value '{value}' from {old_priority} to {new_priority}")
                return True

        logger.warning(f"Value '{value}' not found in priority queue")
        return False

    def get_statistics(self) -> dict:
        """
        Get statistics about the priority queue

        Returns:
            Dictionary with statistics
        """
        if self.is_empty():
            return {
                "size": 0,
                "heap_type": self.heap_type.value,
                "is_empty": True
            }

        priorities = [item[1] for item in self.heap]
        return {
            "size": self.size,
            "heap_type": self.heap_type.value,
            "is_empty": False,
            "max_priority": max(priorities),
            "min_priority": min(priorities),
            "top_priority": self.heap[0][1],
            "top_value": self.heap[0][0]
        }

    def __str__(self) -> str:
        """String representation of priority queue"""
        return f"PriorityQueue(type={self.heap_type.value}, size={self.size}, items={self.heap})"

    def __repr__(self) -> str:
        """String representation for debugging"""
        return self.__str__()

