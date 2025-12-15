# Hash Table and Priority Queue System

A comprehensive full-stack application demonstrating hash table and priority queue implementations with REST API backend and interactive web frontend.

## 🎯 Project Overview

This project implements:
- **Hash Table** with collision handling (chaining and linear probing)
- **Priority Queue** using binary heap (min-heap and max-heap)
- **REST API** backend using FastAPI
- **Interactive Web UI** with HTML, CSS, and JavaScript
- **Performance Comparison** between hash table and linear search
- **Comprehensive Logging** and error handling
- **Enterprise-level Architecture** with MVC pattern

## 📁 Project Structure

```
csc506_M5/
├── backend/
│   ├── models/              # Data structures (Hash Table, Priority Queue)
│   │   ├── hash_table.py
│   │   ├── priority_queue.py
│   │   └── __init__.py
│   ├── services/            # Business logic layer
│   │   ├── hash_table_service.py
│   │   ├── priority_queue_service.py
│   │   ├── performance_service.py
│   │   └── __init__.py
│   ├── controllers/         # REST API endpoints
│   │   ├── hash_table_controller.py
│   │   ├── priority_queue_controller.py
│   │   ├── performance_controller.py
│   │   └── __init__.py
│   ├── config/              # Configuration and logging
│   │   ├── logging_config.py
│   │   └── __init__.py
│   └── main.py              # Application entry point
├── frontend/
│   ├── css/
│   │   └── styles.css       # Application styles
│   ├── js/
│   │   └── app.js           # Frontend logic
│   └── index.html           # Main HTML page
├── tests/                   # Unit and integration tests
├── docs/                    # Documentation
│   ├── HASHING.md          # Perfect vs Non-Perfect Hashing
│   ├── API.md              # API Documentation
│   └── ARCHITECTURE.md     # System Architecture
├── logs/                    # Application logs
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🚀 Features

### Hash Table
- ✅ Two collision resolution strategies: Chaining and Linear Probing
- ✅ Insert, search, and delete operations
- ✅ Bulk insert with 100+ items
- ✅ Statistics tracking (load factor, collisions, chain lengths)
- ✅ Configurable capacity

### Priority Queue
- ✅ Binary heap implementation (min-heap and max-heap)
- ✅ Insert, extract, peek, search, and delete operations
- ✅ Heap property verification
- ✅ Priority-based ordering
- ✅ Statistics tracking

### Performance Testing
- ✅ Hash table vs linear search comparison
- ✅ Stress testing with 1000+ items
- ✅ Detailed timing metrics
- ✅ Load factor analysis
- ✅ Collision tracking

### Additional Features
- ✅ REST API with automatic Swagger documentation
- ✅ Interactive web interface
- ✅ Real-time console output
- ✅ Comprehensive error handling
- ✅ File and console logging
- ✅ CORS support for frontend-backend communication

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package installer)

## 🔧 Installation

### 1. Clone or Download the Project

```bash
cd C:\Users\prose\IdeaProjects\csc506_M5
```

### 2. Create Virtual Environment (Optional but Recommended)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

## 🎮 Running the Application

### Start the Backend Server

```powershell
cd backend
python main.py
```

The server will start on `http://localhost:8000`

### Access the Application

- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **Alternative API Docs**: http://localhost:8000/api/redoc

## 💻 Usage Guide

### Hash Table Operations

1. **Initialize Hash Table**
   - Set capacity (default: 101)
   - Choose collision strategy (chaining or linear_probing)
   - Click "Initialize Hash Table"

2. **Insert Items**
   - Single insert: Enter key and value
   - Bulk insert: Specify number of items (e.g., 100)

3. **Search Items**
   - Enter key to search
   - View execution time

4. **View Statistics**
   - Load factor
   - Collision count
   - Chain lengths (for chaining)

### Priority Queue Operations

1. **Initialize Priority Queue**
   - Choose heap type (max_heap or min_heap)
   - Click "Initialize Priority Queue"

2. **Insert Items**
   - Single insert: Enter value and priority
   - Bulk insert: Specify number of items

3. **Extract/Peek**
   - Extract: Remove highest priority item
   - Peek: View highest priority without removing

4. **Verify Heap**
   - Check if heap property is maintained

### Performance Testing

1. **Compare Search Performance**
   - Set dataset size (e.g., 100)
   - Set number of searches (e.g., 50)
   - Choose collision strategy
   - View speedup factor

2. **Stress Test**
   - Set maximum items (e.g., 1000)
   - Analyze performance under load

## 📊 Performance Results

### Expected Results

With 100 items and 50 searches:
- **Hash Table**: ~0.01-0.02 ms average search time
- **Linear Search**: ~0.2-0.3 ms average search time
- **Speedup**: 15-30x faster

### Factors Affecting Performance

- Dataset size
- Load factor
- Collision strategy
- Key distribution
- Hardware specifications

## 🏗️ Architecture

### MVC Pattern

- **Models**: Data structures (Hash Table, Priority Queue)
- **Views**: REST API responses (JSON)
- **Controllers**: API endpoint handlers

### Service Layer

Business logic separated from controllers:
- Hash Table Service
- Priority Queue Service
- Performance Service

### Benefits

- Separation of concerns
- Testability
- Maintainability
- Scalability

## 📝 API Endpoints

### Hash Table
- `POST /api/hashtable/init` - Initialize hash table
- `POST /api/hashtable/insert` - Insert item
- `POST /api/hashtable/bulk-insert` - Bulk insert
- `POST /api/hashtable/search` - Search item
- `POST /api/hashtable/delete` - Delete item
- `GET /api/hashtable/statistics` - Get statistics
- `GET /api/hashtable/items` - Get all items
- `POST /api/hashtable/clear` - Clear all items

### Priority Queue
- `POST /api/priorityqueue/init` - Initialize priority queue
- `POST /api/priorityqueue/insert` - Insert item
- `POST /api/priorityqueue/bulk-insert` - Bulk insert
- `POST /api/priorityqueue/extract` - Extract top item
- `GET /api/priorityqueue/peek` - Peek at top item
- `POST /api/priorityqueue/search` - Search item
- `POST /api/priorityqueue/delete` - Delete item
- `GET /api/priorityqueue/statistics` - Get statistics
- `GET /api/priorityqueue/items` - Get all items
- `GET /api/priorityqueue/items-sorted` - Get sorted items
- `GET /api/priorityqueue/verify` - Verify heap property
- `POST /api/priorityqueue/clear` - Clear all items

### Performance
- `POST /api/performance/compare` - Compare performance
- `POST /api/performance/stress-test` - Stress test
- `POST /api/performance/generate-data` - Generate test data

See [API.md](docs/API.md) for detailed documentation.

## 📚 Documentation

- **[HASHING.md](docs/HASHING.md)**: Comprehensive guide on perfect vs non-perfect hashing with examples
- **[API.md](docs/API.md)**: Complete REST API documentation with request/response examples
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)**: System architecture and design decisions

## 🧪 Testing

### Unit Tests

```powershell
cd tests
pytest test_hash_table.py
pytest test_priority_queue.py
```

### Integration Tests

```powershell
pytest test_api.py
```

## 📈 Logging

Logs are stored in the `logs/` directory with the format:
```
logs/app_YYYYMMDD.log
```

Log levels:
- **INFO**: General information
- **DEBUG**: Detailed debugging information
- **WARNING**: Warning messages
- **ERROR**: Error messages

## 🎓 Educational Content

### Hash Tables

Learn about:
- Hash functions
- Collision handling strategies
- Load factor impact
- Perfect vs non-perfect hashing
- Time complexity analysis

### Priority Queues

Learn about:
- Binary heap structure
- Heap property maintenance
- Heapify operations
- Time complexity analysis
- Applications (task scheduling, Dijkstra's algorithm)

## 🔍 Troubleshooting

### Port Already in Use

```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process by PID
taskkill /PID <process_id> /F
```

### Module Not Found

```powershell
# Ensure dependencies are installed
pip install -r requirements.txt

# Check Python path
python -c "import sys; print(sys.path)"
```

### CORS Issues

- Check that backend is running on port 8000
- Verify CORS middleware is enabled
- Check browser console for errors

## 🚦 Success Criteria

✅ Hash table correctly stores and retrieves key-value pairs  
✅ Collision handling works properly  
✅ Priority queue maintains heap property  
✅ Performance testing shows hash table is faster than linear search  
✅ Analysis explains hashing concepts  
✅ Code includes proper error handling  
✅ User-friendly output and interface  
✅ REST API communication between frontend and backend  
✅ Enterprise-like directory structure  
✅ Comprehensive logging  

## 👨‍💻 Development

### Adding New Features

1. Add model in `backend/models/`
2. Create service in `backend/services/`
3. Add controller in `backend/controllers/`
4. Update frontend in `frontend/`
5. Document in `docs/`

### Code Style

- Follow PEP 8 for Python code
- Use type hints
- Write docstrings for functions
- Add logging statements
- Handle errors gracefully

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgments

- FastAPI framework
- Python standard library
- Modern web technologies (HTML5, CSS3, ES6)

## 📧 Support

For issues or questions:
1. Check documentation in `docs/` folder
2. Review API documentation at `/api/docs`
3. Check application logs in `logs/` folder
4. Review console output in web interface

## 🎉 Conclusion

This project demonstrates a complete implementation of fundamental data structures with modern web technologies. It showcases:

- Data structure implementation
- REST API design
- Frontend-backend communication
- Performance analysis
- Enterprise architecture patterns
- Comprehensive documentation

Perfect for learning and understanding hash tables and priority queues in a practical, interactive way!

