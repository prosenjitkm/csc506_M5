# Perfect vs Non-Perfect Hashing

## Introduction

This document explains the fundamental concepts of hashing, with a focus on the difference between perfect and non-perfect hash functions, including practical examples and implementation considerations.

## What is Hashing?

Hashing is a technique used to uniquely identify a specific object from a group of similar objects. It uses a hash function to compute an index into an array of buckets or slots, from which the desired value can be found.

### Hash Function Properties

A good hash function should have these characteristics:

1. **Deterministic**: The same input always produces the same output
2. **Uniform Distribution**: Keys are evenly distributed across the hash table
3. **Fast Computation**: O(1) time complexity
4. **Minimize Collisions**: Different keys should map to different indices when possible

## Perfect Hashing

### Definition

A hash function is considered **perfect** if it maps each key in the dataset to a unique index with **no collisions**. This means every key gets its own unique slot in the hash table.

### Characteristics

- **No collisions**: Each key maps to a unique index
- **Static dataset**: Requires knowing all keys in advance
- **Optimal space usage**: Table size equals number of keys
- **O(1) guaranteed**: All operations are constant time with no collision resolution needed

### Example 1: Perfect Hashing with Sequential Keys

**Scenario**: Store employee IDs {100, 101, 102, 103, 104}

```
Keys: {100, 101, 102, 103, 104}
Table size: 5
Hash function: h(key) = key - 100

Mapping:
100 → h(100) = 0
101 → h(101) = 1
102 → h(102) = 2
103 → h(103) = 3
104 → h(104) = 4
```

**Result**: Perfect hashing - no collisions!

### Example 2: Perfect Hashing with Division

**Scenario**: Store specific values {10, 20, 30, 40, 50}

```
Keys: {10, 20, 30, 40, 50}
Table size: 5
Hash function: h(key) = (key / 10) - 1

Mapping:
10 → h(10) = 0
20 → h(20) = 1
30 → h(30) = 2
40 → h(40) = 3
50 → h(50) = 4
```

**Result**: Perfect hashing - no collisions!

### Example 3: Perfect Hashing with String Keys

**Scenario**: Store days of the week (first letter only)

```
Keys: {Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday}
Abbreviate to: {M, T, W, R, F, S, U}
Table size: 7

Hash function: Custom mapping
M → 0
T → 1  
W → 2
R → 3 (Thursday)
F → 4
S → 5
U → 6 (Sunday)
```

**Result**: Perfect hashing with custom assignment!

### Advantages of Perfect Hashing

1. **Guaranteed O(1) operations**: No worst-case scenarios
2. **No collision resolution overhead**: Simpler implementation
3. **Predictable performance**: Consistent timing
4. **Optimal memory usage**: No wasted space for collision handling

### Disadvantages of Perfect Hashing

1. **Requires static dataset**: All keys must be known in advance
2. **Difficult to design**: Finding perfect hash function is non-trivial
3. **Not scalable**: Adding new keys may break the perfect property
4. **Limited practical applications**: Most real-world scenarios have dynamic data

## Non-Perfect Hashing

### Definition

A hash function is **non-perfect** when it produces collisions - multiple keys mapping to the same index. This is the standard approach for dynamic datasets where keys are not known in advance.

### Characteristics

- **Collisions occur**: Multiple keys map to the same index
- **Dynamic dataset**: Can handle unknown keys
- **Collision resolution required**: Need strategies like chaining or open addressing
- **Average O(1)**: Good performance on average, but worst-case can be O(n)

### Example 1: Non-Perfect Hashing with Modulo

**Scenario**: Store values {10, 15, 20, 25, 30}

```
Keys: {10, 15, 20, 25, 30}
Table size: 5
Hash function: h(key) = key % 5

Mapping:
10 → h(10) = 0
15 → h(15) = 0  ← COLLISION!
20 → h(20) = 0  ← COLLISION!
25 → h(25) = 0  ← COLLISION!
30 → h(30) = 0  ← COLLISION!
```

**Result**: Non-perfect hashing - all keys collide!

### Example 2: Non-Perfect Hashing with Better Distribution

**Scenario**: Store values {12, 25, 37, 49, 51, 63}

```
Keys: {12, 25, 37, 49, 51, 63}
Table size: 7
Hash function: h(key) = key % 7

Mapping:
12 → h(12) = 5
25 → h(25) = 4
37 → h(37) = 2
49 → h(49) = 0
51 → h(51) = 2  ← COLLISION with 37!
63 → h(63) = 0  ← COLLISION with 49!
```

**Result**: Non-perfect hashing with some collisions

### Example 3: Non-Perfect Hashing with String Keys

**Scenario**: Store names {"Alice", "Bob", "Charlie", "David"}

```
Keys: {"Alice", "Bob", "Charlie", "David"}
Table size: 10
Hash function: h(key) = sum(ASCII values) % 10

Mapping:
"Alice"   → (65+108+105+99+101) % 10 = 8
"Bob"     → (66+111+98) % 10 = 5
"Charlie" → (67+104+97+114+108+105+101) % 10 = 6
"David"   → (68+97+118+105+100) % 10 = 8  ← COLLISION with Alice!
```

**Result**: Non-perfect hashing with collision between Alice and David

## Collision Resolution Strategies

Since non-perfect hashing is the norm in practice, we need strategies to handle collisions:

### 1. Chaining (Separate Chaining)

Each bucket contains a linked list of all elements that hash to that index.

```
Index 0: [49] → [63] → NULL
Index 2: [37] → [51] → NULL
Index 4: [25] → NULL
Index 5: [12] → NULL
```

**Pros:**
- Simple to implement
- Handles high load factors well
- Never "fills up"

**Cons:**
- Extra memory for pointers
- Cache performance issues
- Linked list traversal overhead

### 2. Linear Probing (Open Addressing)

When a collision occurs, search sequentially for the next available slot.

```
If index i is occupied:
Try index (i + 1) % table_size
Then (i + 2) % table_size
Then (i + 3) % table_size
...until empty slot found
```

**Pros:**
- Better cache performance
- No extra memory for pointers
- All data in contiguous memory

**Cons:**
- Primary clustering
- Performance degrades with high load factor
- Deletion is complex (requires lazy deletion)

### 3. Quadratic Probing

Similar to linear probing but uses quadratic function: (i + j²) % table_size

### 4. Double Hashing

Uses a second hash function to determine the probe sequence.

## Load Factor and Performance

**Load Factor (α)** = Number of elements / Table size

- α < 0.7: Good performance for most hash functions
- α = 0.7 - 0.9: Performance starts degrading
- α > 0.9: Significant performance degradation

### Performance Comparison

| Load Factor | Chaining (avg) | Linear Probing (avg) |
|-------------|----------------|---------------------|
| 0.5         | 1.25           | 1.50                |
| 0.75        | 1.37           | 2.50                |
| 0.9         | 1.45           | 5.50                |

## Implementation in This Project

### Hash Table Implementation

Our hash table supports both collision resolution strategies:

1. **Chaining**: Default method, uses linked lists
2. **Linear Probing**: Alternative method with lazy deletion

```python
# Chaining example
ht = HashTable(capacity=101, collision_strategy=CollisionStrategy.CHAINING)

# Linear probing example
ht = HashTable(capacity=101, collision_strategy=CollisionStrategy.LINEAR_PROBING)
```

### Hash Function Used

```python
def _hash_function(self, key):
    return hash(key) % self.capacity
```

This is a **non-perfect** hash function suitable for dynamic datasets.

## When to Use Each Approach

### Use Perfect Hashing When:
- Dataset is static and known in advance
- Maximum performance is critical
- You can afford the design time to find perfect function
- Examples: Compiler keyword lookup, static configuration tables

### Use Non-Perfect Hashing When:
- Dataset is dynamic
- Keys are not known in advance
- Flexibility is more important than perfect performance
- Examples: Databases, caches, symbol tables, dictionaries

## Practical Examples in Code

### Perfect Hashing (Conceptual)
```python
# Perfect hash for specific employee IDs
def perfect_hash(employee_id):
    # Works only for IDs 100-104
    return employee_id - 100

# Usage
ids = [100, 101, 102, 103, 104]
table = [None] * 5
for id in ids:
    index = perfect_hash(id)
    table[index] = f"Employee {id}"
```

### Non-Perfect Hashing (Our Implementation)
```python
from models import HashTable, CollisionStrategy

# Create hash table with chaining
ht = HashTable(capacity=101, collision_strategy=CollisionStrategy.CHAINING)

# Insert arbitrary data
ht.insert("user123", {"name": "Alice", "age": 30})
ht.insert("user456", {"name": "Bob", "age": 25})
ht.insert("user789", {"name": "Charlie", "age": 35})

# Search
result = ht.search("user123")  # Returns: {"name": "Alice", "age": 30}
```

## Conclusion

**Perfect hashing** is theoretically ideal but practically limited to specific use cases with static data. **Non-perfect hashing** is the standard approach for real-world applications, accepting collisions as a trade-off for flexibility and dynamic data handling.

Our implementation demonstrates non-perfect hashing with two collision resolution strategies, providing a practical and efficient solution for dynamic key-value storage.

## Further Reading

1. Cormen, T. H., et al. "Introduction to Algorithms" - Chapter 11: Hash Tables
2. Knuth, D. E. "The Art of Computer Programming, Volume 3: Sorting and Searching"
3. "Universal Hashing" and "Perfect Hashing" - Advanced topics in hash function design

