"""
Hash Table Implementation with Collision Handling
Supports both chaining and linear probing collision resolution strategies
"""
import logging
from typing import Any, Optional, List, Tuple
from enum import Enum

logger = logging.getLogger(__name__)


class CollisionStrategy(Enum):
    """Enumeration for collision handling strategies"""
    CHAINING = "chaining"
    LINEAR_PROBING = "linear_probing"


class HashNode:
    """Node for chaining collision resolution"""
    def __init__(self, key: Any, value: Any):
        self.key = key
        self.value = value
        self.next: Optional['HashNode'] = None


class HashTable:
    """
    Hash Table implementation with configurable collision handling

    Attributes:
        capacity: The size of the hash table
        size: Current number of elements
        collision_strategy: Method for handling collisions
        table: The underlying storage structure
        collision_count: Track number of collisions
    """

    def __init__(self, capacity: int = 101, collision_strategy: CollisionStrategy = CollisionStrategy.CHAINING):
        """
        Initialize hash table

        Args:
            capacity: Initial capacity (default 101, a prime number)
            collision_strategy: Strategy for collision handling
        """
        self.capacity = capacity
        self.size = 0
        self.collision_strategy = collision_strategy
        self.collision_count = 0

        # Initialize table based on collision strategy
        if collision_strategy == CollisionStrategy.CHAINING:
            self.table: List[Optional[HashNode]] = [None] * capacity
        else:  # LINEAR_PROBING
            self.table: List[Optional[Tuple[Any, Any, bool]]] = [None] * capacity  # (key, value, is_deleted)

        logger.info(f"HashTable initialized with capacity={capacity}, strategy={collision_strategy.value}")

    def _hash_function(self, key: Any) -> int:
        """
        Simple hash function using Python's built-in hash and modulo

        Args:
            key: The key to hash

        Returns:
            Hash value (index in table)
        """
        return hash(key) % self.capacity

    def _secondary_hash(self, key: Any) -> int:
        """
        Secondary hash function for double hashing (optional enhancement)

        Args:
            key: The key to hash

        Returns:
            Secondary hash value
        """
        return 1 + (hash(key) % (self.capacity - 1))

    def insert(self, key: Any, value: Any) -> bool:
        """
        Insert a key-value pair into the hash table

        Args:
            key: The key to insert
            value: The value associated with the key

        Returns:
            True if insertion successful, False otherwise
        """
        if self.collision_strategy == CollisionStrategy.CHAINING:
            return self._insert_chaining(key, value)
        else:
            return self._insert_linear_probing(key, value)

    def _insert_chaining(self, key: Any, value: Any) -> bool:
        """Insert using chaining collision resolution"""
        index = self._hash_function(key)

        # Check if key already exists and update
        current = self.table[index]
        while current:
            if current.key == key:
                current.value = value
                logger.debug(f"Updated existing key '{key}' at index {index}")
                return True
            current = current.next

        # Insert new node at the beginning of the chain
        new_node = HashNode(key, value)
        if self.table[index] is not None:
            self.collision_count += 1
            logger.debug(f"Collision at index {index}, using chaining")
        new_node.next = self.table[index]
        self.table[index] = new_node
        self.size += 1

        logger.debug(f"Inserted key '{key}' with value '{value}' at index {index}")
        return True

    def _insert_linear_probing(self, key: Any, value: Any) -> bool:
        """Insert using linear probing collision resolution"""
        if self.size >= self.capacity:
            logger.warning("Hash table is full, cannot insert")
            return False

        index = self._hash_function(key)
        original_index = index
        probes = 0

        while self.table[index] is not None:
            # Check if it's the same key (update) or a deleted slot
            if self.table[index][2]:  # is_deleted flag
                break
            if self.table[index][0] == key:
                self.table[index] = (key, value, False)
                logger.debug(f"Updated existing key '{key}' at index {index}")
                return True

            # Linear probing
            index = (index + 1) % self.capacity
            probes += 1

            if index == original_index:
                logger.warning("Hash table is full after probing")
                return False

        if probes > 0:
            self.collision_count += 1
            logger.debug(f"Collision at index {original_index}, resolved after {probes} probes")

        self.table[index] = (key, value, False)
        self.size += 1
        logger.debug(f"Inserted key '{key}' with value '{value}' at index {index}")
        return True

    def search(self, key: Any) -> Optional[Any]:
        """
        Search for a key in the hash table

        Args:
            key: The key to search for

        Returns:
            The value associated with the key, or None if not found
        """
        if self.collision_strategy == CollisionStrategy.CHAINING:
            return self._search_chaining(key)
        else:
            return self._search_linear_probing(key)

    def _search_chaining(self, key: Any) -> Optional[Any]:
        """Search using chaining collision resolution"""
        index = self._hash_function(key)
        current = self.table[index]

        while current:
            if current.key == key:
                logger.debug(f"Found key '{key}' with value '{current.value}'")
                return current.value
            current = current.next

        logger.debug(f"Key '{key}' not found")
        return None

    def _search_linear_probing(self, key: Any) -> Optional[Any]:
        """Search using linear probing collision resolution"""
        index = self._hash_function(key)
        original_index = index

        while self.table[index] is not None:
            if not self.table[index][2] and self.table[index][0] == key:  # Not deleted and key matches
                logger.debug(f"Found key '{key}' with value '{self.table[index][1]}'")
                return self.table[index][1]

            index = (index + 1) % self.capacity
            if index == original_index:
                break

        logger.debug(f"Key '{key}' not found")
        return None

    def delete(self, key: Any) -> bool:
        """
        Delete a key from the hash table

        Args:
            key: The key to delete

        Returns:
            True if deletion successful, False if key not found
        """
        if self.collision_strategy == CollisionStrategy.CHAINING:
            return self._delete_chaining(key)
        else:
            return self._delete_linear_probing(key)

    def _delete_chaining(self, key: Any) -> bool:
        """Delete using chaining collision resolution"""
        index = self._hash_function(key)
        current = self.table[index]
        prev = None

        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.table[index] = current.next
                self.size -= 1
                logger.debug(f"Deleted key '{key}' from index {index}")
                return True
            prev = current
            current = current.next

        logger.debug(f"Key '{key}' not found for deletion")
        return False

    def _delete_linear_probing(self, key: Any) -> bool:
        """Delete using linear probing collision resolution (lazy deletion)"""
        index = self._hash_function(key)
        original_index = index

        while self.table[index] is not None:
            if not self.table[index][2] and self.table[index][0] == key:
                # Lazy deletion: mark as deleted
                self.table[index] = (self.table[index][0], self.table[index][1], True)
                self.size -= 1
                logger.debug(f"Deleted key '{key}' from index {index}")
                return True

            index = (index + 1) % self.capacity
            if index == original_index:
                break

        logger.debug(f"Key '{key}' not found for deletion")
        return False

    def get_load_factor(self) -> float:
        """Calculate the load factor (size/capacity)"""
        return self.size / self.capacity if self.capacity > 0 else 0

    def get_statistics(self) -> dict:
        """
        Get hash table statistics

        Returns:
            Dictionary containing various statistics
        """
        stats = {
            "capacity": self.capacity,
            "size": self.size,
            "load_factor": self.get_load_factor(),
            "collision_count": self.collision_count,
            "collision_strategy": self.collision_strategy.value
        }

        if self.collision_strategy == CollisionStrategy.CHAINING:
            # Calculate chain lengths
            chain_lengths = []
            max_chain_length = 0
            for bucket in self.table:
                length = 0
                current = bucket
                while current:
                    length += 1
                    current = current.next
                chain_lengths.append(length)
                max_chain_length = max(max_chain_length, length)

            stats["max_chain_length"] = max_chain_length
            stats["avg_chain_length"] = sum(chain_lengths) / len(chain_lengths) if chain_lengths else 0

        return stats

    def get_all_items(self) -> List[Tuple[Any, Any]]:
        """
        Get all key-value pairs in the hash table

        Returns:
            List of (key, value) tuples
        """
        items = []

        if self.collision_strategy == CollisionStrategy.CHAINING:
            for bucket in self.table:
                current = bucket
                while current:
                    items.append((current.key, current.value))
                    current = current.next
        else:  # LINEAR_PROBING
            for entry in self.table:
                if entry and not entry[2]:  # Not None and not deleted
                    items.append((entry[0], entry[1]))

        return items

    def clear(self):
        """Clear all items from the hash table"""
        if self.collision_strategy == CollisionStrategy.CHAINING:
            self.table = [None] * self.capacity
        else:
            self.table = [None] * self.capacity
        self.size = 0
        self.collision_count = 0
        logger.info("Hash table cleared")

