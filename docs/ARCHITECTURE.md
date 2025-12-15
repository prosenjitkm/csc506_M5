# System Architecture
The MVC pattern with service layer provides excellent foundation for growth while keeping the codebase clean and understandable.

- ✅ Production-ready patterns
- ✅ Educational value
- ✅ Maintainable codebase
- ✅ Scalable structure
- ✅ Clear separation of concerns
This architecture provides:

## Conclusion

6. **Documentation**: Auto-generated from code
5. **CI/CD**: Automated testing and deployment
4. **Monitoring**: Grafana dashboards
3. **Message Queue**: Celery for background tasks
2. **Caching**: Redis for frequently accessed data
1. **Database Integration**: PostgreSQL for persistence

### Technical Improvements

8. **Multiple Structures**: Multiple instances simultaneously
7. **Advanced Metrics**: Memory usage, CPU time
6. **Real-time**: WebSocket for live updates
5. **Export**: Download results as CSV/JSON
4. **History**: Track operations over time
3. **Comparison**: Side-by-side strategy comparison
2. **Visualization**: Animated tree/table views
1. **Persistence**: Save/load data structures

### Potential Features

## Future Enhancements

- Simple deployment
- Easy asset management
- Standard web structure
**Benefits**:

```
└── index.html    # Entry point
├── assets/       # Images, etc.
├── js/           # Logic
├── css/          # Styles
frontend/
```
### Frontend Organization

- Test-friendly
- Scalable structure
- Easy to locate code
- Clear separation of concerns
**Benefits**:

```
└── main.py       # Entry point
├── config/       # Configuration
├── controllers/  # API endpoints
├── services/     # Business logic
├── models/       # Pure data structures
backend/
```
### Backend Organization

## Directory Structure Rationale

```
         [Redis/Database]
              ↓
         [FastAPI Instances]
              ↓
         [Load Balancer]
              ↓
[Browser] ←→ [Nginx/CDN] ←→ [Frontend Assets]
```
### Production (Recommended)

```
              └── Static Files (Frontend)
              ├── Backend Logic
[Browser] ←→ [FastAPI Server :8000]
```
### Development

## Deployment Architecture

- Cross-browser compatibility
- API integration tests
- UI interaction tests (manual)
### Frontend Tests

- Measure response times
- Stress testing with large datasets
- Load testing with multiple requests
### Performance Tests

- Database interactions (if added)
- Full request/response cycle
- Test API endpoints
### Integration Tests

- Edge cases and error conditions
- Mock dependencies
- Test individual data structure methods
### Unit Tests

## Testing Strategy

6. **CORS**: Restrict to specific origins
5. **HTTPS**: Encrypted communication
4. **Input Validation**: Comprehensive sanitization
3. **Rate Limiting**: Prevent abuse
2. **Authorization**: Role-based access control
1. **Authentication**: JWT tokens or OAuth2

### Production Requirements

- No input sanitization beyond type checking
- No rate limiting
- No authentication/authorization
- CORS: Allow all origins

### Current Implementation (Development)

## Security Considerations

   - Error tracking (Sentry)
   - Application performance monitoring
   - Metrics collection (Prometheus)
4. **Monitoring**:

   - Horizontal scaling
   - Load balancing
   - Docker containerization
3. **Deployment**:

   - Connection pooling
   - Use async operations throughout
   - Add locking mechanisms
2. **Concurrency**:

   - Support multiple instances
   - Store data structures in Redis/database
   - Use session management
1. **State Management**:

### Production Improvements

- Single server instance
- In-memory storage (data lost on restart)
- Global service instances (not thread-safe for concurrent requests)

### Current Limitations (Single Instance)

## Scalability Considerations

- **Minimal Middleware**: Only CORS and essential middleware
- **JSON Serialization**: Fast JSON encoding/decoding
- **Async Support**: FastAPI's async capabilities

### API Performance

- **Verification**: Optional heap property checking
- **In-place Operations**: Minimize memory allocation
- **Array-based Heap**: O(1) index calculation

### Priority Queue

- **Strategy Selection**: User can choose based on use case
- **Load Factor Monitoring**: Track collisions and chain lengths
- **Capacity**: Default 101 (prime number for better distribution)

### Hash Table

## Performance Considerations

- Example values in schema
- Request/response models using Pydantic
- Automatic Swagger UI at `/api/docs`

### Documentation

```
}
  "execution_time_ms": 0.0123
  "data": {...},
  "message": "...",
  "success": true/false,
{
```json

All endpoints return consistent response format:

### Consistency

- Stateless (except for global service instances for demo purposes)
- JSON request/response
- HTTP methods: GET (read), POST (create/action)
- Resource-based URLs: `/api/hashtable`, `/api/priorityqueue`

### RESTful Principles

## API Design Decisions

```
YYYY-MM-DD HH:MM:SS - module_name - LEVEL - message
```
### Log Format

- **Main App**: INFO (lifecycle events)
- **Controllers**: INFO (API calls)
- **Services**: INFO (business operations)
- **Models**: DEBUG (detailed operations)

### Logging Levels by Component

- Configurable log levels
- Structured format with timestamps
- Daily log files: `logs/app_YYYYMMDD.log`
- Dual output: File and console

**File**: `backend/config/logging_config.py`
### Configuration

## Logging Architecture

   ```
   }
       logToConsole('Error: ' + error.message, 'error');
   } catch (error) {
       logToConsole('Success', 'success');
       const result = await apiRequest('/hashtable/insert', 'POST', data);
   try {
   ```javascript
4. **Frontend Level**: User-friendly messages

   ```
       raise HTTPException(status_code=500, detail=str(e))
       logger.error(f"Controller error: {e}")
   except Exception as e:
       return result
       result = service.insert(key, value)
   try:
   ```python
3. **Controller Level**: HTTP errors

   ```
       return {"success": False, "message": str(e)}
       logger.error(f"Service error: {e}")
   except Exception as e:
       result = self.hash_table.insert(key, value)
   try:
   ```python
2. **Service Level**: Business logic errors

   ```
       return False
       logger.error(f"Error: {e}")
   except Exception as e:
       # Operation
   try:
   ```python
1. **Model Level**: Data structure errors

### Levels of Error Handling

## Error Handling Strategy

```
    | - Display result in console
User Interface
    ↓
    | - Return JSON response
Controller
    ↓
    | - Add execution time
Service
    ↓
    | - Return success/failure
    | - Insert data
    | - Handle collisions
    | - Execute hash function
Model (hash_table.py)
    ↓
    | - Format response
    | - End timing
    | - Call model method
    | - Start timing
Service (hash_table_service.py)
    ↓
    | - Call service method
    | - Validate request (Pydantic)
Controller (hash_table_controller.py)
    ↓
FastAPI Router
    ↓
    | Body: {"key": "user123", "value": {...}}
    | HTTP POST /api/hashtable/insert
    ↓
User Interface (Browser)
```

### Request Flow (Example: Insert Operation)

## Data Flow

- Faster load times
- Sufficient for project requirements
- Easier to understand for educational purposes
- Simpler setup (no build process)
**Rationale**:

**Decision**: Vanilla JavaScript instead of React/Vue/Angular
### No External Frontend Framework

  - Modern DOM manipulation
  - Fetch API for HTTP requests
  - Async/await for API calls
- **JavaScript (ES6+)**: Logic and API communication
- **CSS3**: Styling with modern features (Grid, Flexbox)
- **HTML5**: Structure
### Frontend

  - Strong standard library
  - Type hints for better code quality
- **Python 3.8+**: Programming language

  - Hot reload in development
  - Fast and lightweight
- **Uvicorn**: ASGI server

  - High performance
  - Async support
  - Type validation with Pydantic
  - Automatic API documentation (Swagger/OpenAPI)
- **FastAPI**: Modern Python web framework
### Backend

## Technology Stack

**Rationale**: Simplifies API for controllers, adds cross-cutting concerns.

```
    return {"success": success, "execution_time_ms": ...}
    end_time = time.perf_counter()
    success = self.hash_table.insert(key, value)
    start_time = time.perf_counter()
    # Wraps model operation with timing and error handling
def insert(self, key, value) -> Dict[str, Any]:
```python

Service layer provides simplified interface to complex data structures:
### 4. Facade Pattern

**Rationale**: Encapsulates object creation and configuration.

```
self.hash_table = HashTable(capacity=capacity, collision_strategy=strategy)
```python

Service classes create and manage model instances:
### 3. Factory Pattern (Implicit)

**Rationale**: Allows runtime selection of collision handling strategy.

```
    LINEAR_PROBING = "linear_probing"
    CHAINING = "chaining"
class CollisionStrategy(Enum):
```python

Hash table supports multiple collision resolution strategies:
### 2. Strategy Pattern

**Rationale**: Allows users to work with the same hash table/priority queue across multiple API calls.

```
ht_service: HashTableService = None
# Global service instance
```python

Controllers maintain global service instances to preserve state during the application lifecycle.
### 1. Singleton Pattern (Implicit)

## Design Patterns

- Real-time console output
- Display results
- API calls to backend
- User interaction
**Responsibilities**:

- **js/app.js**: Frontend logic and API communication
- **css/styles.css**: Styling
- **index.html**: Single-page application

Web-based user interface:

**Location**: `frontend/`
### Views Layer

- Transform data between layers
- Coordinate between models and controllers
- Data generation for testing
- Performance measurement
- Business logic
**Responsibilities**:

- **performance_service.py**: Performance comparison logic
- **priority_queue_service.py**: Priority queue operations with timing
- **hash_table_service.py**: Hash table operations with timing

Contains business logic:

**Location**: `backend/services/`
### Service Layer

- Error handling and HTTP status codes
- Return JSON responses
- Call service layer methods
- Request validation (using Pydantic models)
- Handle HTTP requests/responses
**Responsibilities**:

- **performance_controller.py**: Performance testing endpoints
- **priority_queue_controller.py**: Priority queue endpoints
- **hash_table_controller.py**: Hash table endpoints

Contains REST API endpoint handlers:

**Location**: `backend/controllers/`
### Controllers Layer

- No knowledge of HTTP/REST
- Property maintenance (heap property, collision handling)
- Internal operations (insert, delete, search)
- Data structure logic
**Responsibilities**:

- **priority_queue.py**: Binary heap implementation (min/max heap)
- **hash_table.py**: Hash table with chaining and linear probing

Contains the core data structure implementations:

**Location**: `backend/models/`
### Models Layer

## Architecture Pattern: MVC (Model-View-Controller)

This document describes the architecture and design decisions for the Hash Table and Priority Queue System.

## Overview


