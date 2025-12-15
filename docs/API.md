# Data Structures API - REST API Documentation

## Base URL

```
http://localhost:8000/api
```

## API Documentation

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`

---

## Hash Table Endpoints

### Initialize Hash Table

**POST** `/hashtable/init`

Initialize or reinitialize the hash table with specified configuration.

**Request Body:**
```json
{
  "capacity": 101,
  "collision_strategy": "chaining"
}
```

**Parameters:**
- `capacity` (integer): Hash table capacity (default: 101)
- `collision_strategy` (string): "chaining" or "linear_probing" (default: "chaining")

**Response:**
```json
{
  "success": true,
  "message": "Hash table initialized successfully",
  "capacity": 101,
  "collision_strategy": "chaining"
}
```

---

### Insert Item

**POST** `/hashtable/insert`

Insert a key-value pair into the hash table.

**Request Body:**
```json
{
  "key": "user123",
  "value": {
    "name": "Alice",
    "age": 30
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully inserted key 'user123'",
  "execution_time_ms": 0.0234
}
```

---

### Bulk Insert

**POST** `/hashtable/bulk-insert`

Insert multiple key-value pairs at once.

**Request Body:**
```json
{
  "items": [
    {"key": "key1", "value": "value1"},
    {"key": "key2", "value": "value2"},
    {"key": "key3", "value": "value3"}
  ]
}
```

**Response:**
```json
{
  "success": true,
  "total_items": 3,
  "success_count": 3,
  "failed_count": 0,
  "failed_items": [],
  "execution_time_ms": 0.1567
}
```

---

### Search Item

**POST** `/hashtable/search`

Search for a key in the hash table.

**Request Body:**
```json
{
  "key": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "key": "user123",
  "value": {
    "name": "Alice",
    "age": 30
  },
  "message": "Found key 'user123'",
  "execution_time_ms": 0.0123
}
```

---

### Delete Item

**POST** `/hashtable/delete`

Delete a key from the hash table.

**Request Body:**
```json
{
  "key": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully deleted key 'user123'",
  "execution_time_ms": 0.0156
}
```

---

### Get Statistics

**GET** `/hashtable/statistics`

Get hash table statistics.

**Response:**
```json
{
  "success": true,
  "statistics": {
    "capacity": 101,
    "size": 50,
    "load_factor": 0.4950,
    "collision_count": 5,
    "collision_strategy": "chaining",
    "max_chain_length": 3,
    "avg_chain_length": 1.2500
  }
}
```

---

### Get All Items

**GET** `/hashtable/items`

Get all items in the hash table.

**Response:**
```json
{
  "success": true,
  "count": 50,
  "items": [
    {"key": "key1", "value": "value1"},
    {"key": "key2", "value": "value2"}
  ]
}
```

---

### Clear Hash Table

**POST** `/hashtable/clear`

Clear all items from the hash table.

**Response:**
```json
{
  "success": true,
  "message": "Hash table cleared successfully"
}
```

---

## Priority Queue Endpoints

### Initialize Priority Queue

**POST** `/priorityqueue/init`

Initialize or reinitialize the priority queue.

**Request Body:**
```json
{
  "heap_type": "max_heap"
}
```

**Parameters:**
- `heap_type` (string): "min_heap" or "max_heap" (default: "max_heap")

**Response:**
```json
{
  "success": true,
  "message": "Priority queue initialized successfully",
  "heap_type": "max_heap"
}
```

---

### Insert Item

**POST** `/priorityqueue/insert`

Insert an item with priority into the priority queue.

**Request Body:**
```json
{
  "value": "Task A",
  "priority": 10.5
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully inserted value 'Task A' with priority 10.5",
  "execution_time_ms": 0.0189
}
```

---

### Bulk Insert

**POST** `/priorityqueue/bulk-insert`

Insert multiple items with priorities.

**Request Body:**
```json
{
  "items": [
    {"value": "Task A", "priority": 10.5},
    {"value": "Task B", "priority": 5.2},
    {"value": "Task C", "priority": 15.8}
  ]
}
```

**Response:**
```json
{
  "success": true,
  "total_items": 3,
  "success_count": 3,
  "failed_count": 0,
  "failed_items": [],
  "execution_time_ms": 0.2341
}
```

---

### Extract Item

**POST** `/priorityqueue/extract`

Extract the highest priority item from the queue.

**Response:**
```json
{
  "success": true,
  "value": "Task C",
  "priority": 15.8,
  "message": "Extracted value 'Task C' with priority 15.8",
  "execution_time_ms": 0.0167
}
```

---

### Peek Item

**GET** `/priorityqueue/peek`

Peek at the highest priority item without removing it.

**Response:**
```json
{
  "success": true,
  "value": "Task C",
  "priority": 15.8,
  "message": "Top item: value 'Task C' with priority 15.8",
  "execution_time_ms": 0.0045
}
```

---

### Search Item

**POST** `/priorityqueue/search`

Search for a value in the priority queue.

**Request Body:**
```json
{
  "value": "Task A"
}
```

**Response:**
```json
{
  "success": true,
  "value": "Task A",
  "priority": 10.5,
  "message": "Found value 'Task A' with priority 10.5",
  "execution_time_ms": 0.0234
}
```

---

### Delete Item

**POST** `/priorityqueue/delete`

Delete a specific value from the priority queue.

**Request Body:**
```json
{
  "value": "Task A"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully deleted value 'Task A'",
  "execution_time_ms": 0.0198
}
```

---

### Get Statistics

**GET** `/priorityqueue/statistics`

Get priority queue statistics.

**Response:**
```json
{
  "success": true,
  "statistics": {
    "size": 25,
    "heap_type": "max_heap",
    "is_empty": false,
    "min_priority": 1.5,
    "max_priority": 99.8,
    "avg_priority": 45.6
  }
}
```

---

### Get All Items

**GET** `/priorityqueue/items`

Get all items in the priority queue (unordered).

**Response:**
```json
{
  "success": true,
  "count": 25,
  "items": [
    {"value": "Task A", "priority": 10.5},
    {"value": "Task B", "priority": 5.2}
  ]
}
```

---

### Get All Items Sorted

**GET** `/priorityqueue/items-sorted`

Get all items in priority order.

**Response:**
```json
{
  "success": true,
  "count": 25,
  "items": [
    {"value": "Task C", "priority": 99.8},
    {"value": "Task D", "priority": 87.3}
  ]
}
```

---

### Clear Priority Queue

**POST** `/priorityqueue/clear`

Clear all items from the priority queue.

**Response:**
```json
{
  "success": true,
  "message": "Priority queue cleared successfully"
}
```

---

### Verify Heap Property

**GET** `/priorityqueue/verify`

Verify that the heap property is maintained.

**Response:**
```json
{
  "success": true,
  "is_valid": true,
  "message": "Heap property is valid"
}
```

---

## Performance Testing Endpoints

### Compare Search Performance

**POST** `/performance/compare`

Compare hash table search performance vs linear search.

**Request Body:**
```json
{
  "dataset_size": 100,
  "search_count": 50,
  "collision_strategy": "chaining"
}
```

**Response:**
```json
{
  "success": true,
  "results": {
    "dataset_size": 100,
    "search_count": 50,
    "collision_strategy": "chaining",
    "hash_table": {
      "insert_time_ms": 2.5678,
      "total_search_time_ms": 0.5432,
      "avg_search_time_ms": 0.0109,
      "min_search_time_ms": 0.0087,
      "max_search_time_ms": 0.0156,
      "statistics": {
        "capacity": 200,
        "size": 100,
        "load_factor": 0.5,
        "collision_count": 12
      }
    },
    "linear_search": {
      "total_search_time_ms": 12.3456,
      "avg_search_time_ms": 0.2469,
      "min_search_time_ms": 0.0234,
      "max_search_time_ms": 0.4567
    },
    "comparison": {
      "speedup": 22.68,
      "time_saved_ms": 11.8024,
      "performance_improvement_percent": 95.60
    }
  }
}
```

---

### Stress Test Hash Table

**POST** `/performance/stress-test`

Stress test hash table with increasing load.

**Request Body:**
```json
{
  "max_items": 1000,
  "collision_strategy": "chaining"
}
```

**Response:**
```json
{
  "success": true,
  "results": {
    "total_items": 1000,
    "collision_strategy": "chaining",
    "avg_insert_time_ms": 0.0234,
    "max_insert_time_ms": 0.1567,
    "final_statistics": {
      "capacity": 101,
      "size": 1000,
      "load_factor": 9.9010,
      "collision_count": 899
    }
  }
}
```

---

### Generate Test Data

**POST** `/performance/generate-data`

Generate test data for manual testing.

**Request Body:**
```json
{
  "count": 100,
  "key_prefix": "key"
}
```

**Response:**
```json
{
  "success": true,
  "count": 100,
  "items": [
    {"key": "key_0", "value": {"id": 0, "name": "Item 0", "data": 1234}},
    {"key": "key_1", "value": {"id": 1, "name": "Item 1", "data": 5678}}
  ]
}
```

---

## Health Check

**GET** `/api/health`

Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

---

## Error Responses

All endpoints return error responses in the following format:

**Status Code: 400 Bad Request**
```json
{
  "detail": "Hash table not initialized"
}
```

**Status Code: 500 Internal Server Error**
```json
{
  "detail": "Error message describing the issue"
}
```

---

## Common HTTP Status Codes

- `200 OK`: Request successful
- `400 Bad Request`: Invalid request parameters
- `404 Not Found`: Endpoint not found
- `500 Internal Server Error`: Server-side error

---

## Rate Limiting

Currently, there are no rate limits on the API. In a production environment, consider implementing rate limiting to prevent abuse.

---

## CORS

CORS is enabled for all origins in development. In production, configure `allow_origins` to specific domains.

---

## Examples

### Example 1: Insert and Search

```bash
# Initialize hash table
curl -X POST http://localhost:8000/api/hashtable/init \
  -H "Content-Type: application/json" \
  -d '{"capacity": 101, "collision_strategy": "chaining"}'

# Insert item
curl -X POST http://localhost:8000/api/hashtable/insert \
  -H "Content-Type: application/json" \
  -d '{"key": "user123", "value": {"name": "Alice", "age": 30}}'

# Search item
curl -X POST http://localhost:8000/api/hashtable/search \
  -H "Content-Type: application/json" \
  -d '{"key": "user123"}'
```

### Example 2: Priority Queue Operations

```bash
# Initialize priority queue
curl -X POST http://localhost:8000/api/priorityqueue/init \
  -H "Content-Type: application/json" \
  -d '{"heap_type": "max_heap"}'

# Insert items
curl -X POST http://localhost:8000/api/priorityqueue/insert \
  -H "Content-Type: application/json" \
  -d '{"value": "Task A", "priority": 10.5}'

# Extract highest priority
curl -X POST http://localhost:8000/api/priorityqueue/extract
```

### Example 3: Performance Comparison

```bash
# Run performance comparison
curl -X POST http://localhost:8000/api/performance/compare \
  -H "Content-Type: application/json" \
  -d '{"dataset_size": 100, "search_count": 50, "collision_strategy": "chaining"}'
```

