"""
Unit tests for Hash Table implementation
"""
import pytest
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from models.hash_table import HashTable, CollisionStrategy


class TestHashTableChaining:
    """Test hash table with chaining collision resolution"""

    def setup_method(self):
        """Setup test fixtures"""
        self.ht = HashTable(capacity=10, collision_strategy=CollisionStrategy.CHAINING)

    def test_initialization(self):
        """Test hash table initialization"""
        assert self.ht.capacity == 10
        assert self.ht.size == 0
        assert self.ht.collision_strategy == CollisionStrategy.CHAINING

    def test_insert_single(self):
        """Test inserting a single item"""
        assert self.ht.insert("key1", "value1") == True
        assert self.ht.size == 1

    def test_insert_multiple(self):
        """Test inserting multiple items"""
        self.ht.insert("key1", "value1")
        self.ht.insert("key2", "value2")
        self.ht.insert("key3", "value3")
        assert self.ht.size == 3

    def test_search_existing(self):
        """Test searching for existing key"""
        self.ht.insert("key1", "value1")
        result = self.ht.search("key1")
        assert result == "value1"

    def test_search_non_existing(self):
        """Test searching for non-existing key"""
        result = self.ht.search("nonexistent")
        assert result is None

    def test_update_existing(self):
        """Test updating existing key"""
        self.ht.insert("key1", "value1")
        self.ht.insert("key1", "value2")
        assert self.ht.search("key1") == "value2"
        assert self.ht.size == 1  # Size shouldn't increase

    def test_delete_existing(self):
        """Test deleting existing key"""
        self.ht.insert("key1", "value1")
        assert self.ht.delete("key1") == True
        assert self.ht.size == 0
        assert self.ht.search("key1") is None

    def test_delete_non_existing(self):
        """Test deleting non-existing key"""
        assert self.ht.delete("nonexistent") == False

    def test_collision_handling(self):
        """Test collision handling with chaining"""
        # Force collisions by using small capacity
        ht = HashTable(capacity=3, collision_strategy=CollisionStrategy.CHAINING)
        ht.insert("a", 1)
        ht.insert("b", 2)
        ht.insert("c", 3)
        ht.insert("d", 4)

        assert ht.size == 4
        assert ht.search("a") == 1
        assert ht.search("b") == 2
        assert ht.search("c") == 3
        assert ht.search("d") == 4

    def test_load_factor(self):
        """Test load factor calculation"""
        self.ht.insert("key1", "value1")
        self.ht.insert("key2", "value2")
        assert self.ht.get_load_factor() == 0.2

    def test_get_statistics(self):
        """Test statistics retrieval"""
        self.ht.insert("key1", "value1")
        stats = self.ht.get_statistics()
        assert stats["capacity"] == 10
        assert stats["size"] == 1
        assert stats["collision_strategy"] == "chaining"

    def test_clear(self):
        """Test clearing hash table"""
        self.ht.insert("key1", "value1")
        self.ht.insert("key2", "value2")
        self.ht.clear()
        assert self.ht.size == 0
        assert self.ht.search("key1") is None


class TestHashTableLinearProbing:
    """Test hash table with linear probing collision resolution"""

    def setup_method(self):
        """Setup test fixtures"""
        self.ht = HashTable(capacity=10, collision_strategy=CollisionStrategy.LINEAR_PROBING)

    def test_initialization(self):
        """Test hash table initialization"""
        assert self.ht.capacity == 10
        assert self.ht.size == 0
        assert self.ht.collision_strategy == CollisionStrategy.LINEAR_PROBING

    def test_insert_single(self):
        """Test inserting a single item"""
        assert self.ht.insert("key1", "value1") == True
        assert self.ht.size == 1

    def test_insert_until_full(self):
        """Test inserting until table is full"""
        for i in range(10):
            assert self.ht.insert(f"key{i}", f"value{i}") == True
        assert self.ht.size == 10
        # Table is full, next insert should fail
        assert self.ht.insert("overflow", "value") == False

    def test_search_existing(self):
        """Test searching for existing key"""
        self.ht.insert("key1", "value1")
        result = self.ht.search("key1")
        assert result == "value1"

    def test_collision_handling(self):
        """Test collision handling with linear probing"""
        # Force collisions
        ht = HashTable(capacity=5, collision_strategy=CollisionStrategy.LINEAR_PROBING)
        ht.insert("a", 1)
        ht.insert("b", 2)
        ht.insert("c", 3)

        assert ht.search("a") == 1
        assert ht.search("b") == 2
        assert ht.search("c") == 3

    def test_delete_and_reinsert(self):
        """Test deletion and reinsertion"""
        self.ht.insert("key1", "value1")
        self.ht.delete("key1")
        self.ht.insert("key2", "value2")
        assert self.ht.search("key2") == "value2"

    def test_get_all_items(self):
        """Test getting all items"""
        self.ht.insert("key1", "value1")
        self.ht.insert("key2", "value2")
        items = self.ht.get_all_items()
        assert len(items) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

