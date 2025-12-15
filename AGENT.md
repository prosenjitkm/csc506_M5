# 🤖 AGENT.md - Quick Reference for AI Assistants

**READ THIS FIRST to save tokens and avoid known issues!**

---

## 🚨 CRITICAL BUGS ALREADY FIXED

### 1. ✅ Search Not Finding Items (FIXED)
**Symptom**: Search returns "Key not found" after bulk insert  
**Root Cause**: Controller used `result['success']` but service returns `result['found']`  
**Fixed In**: `hash_table_controller.py` line 118, `app.js` line 150  
**Solution**: Changed to use `result['found']`

### 2. ✅ Bulk Insert Method Missing (FIXED)
**Symptom**: `'HashTableService' object has no attribute 'bulk_insert'`  
**Root Cause**: Service had `insert_bulk()` but controller called `bulk_insert()`  
**Fixed In**: `hash_table_service.py`  
**Solution**: Renamed primary method to `bulk_insert()`, added `insert_bulk()` as alias

### 3. ✅ Data Lost After Initialization (FIXED)
**Symptom**: Bulk insert works, search fails after clicking "Initialize"  
**Root Cause**: Initialize creates NEW instance, destroying old data  
**Fixed In**: `app.js` - added warning dialog and auto-check  
**Solution**: Bulk insert now checks if table exists before initializing

### 4. ✅ Performance Comparison Fails (FIXED)
**Symptom**: `'HashTableService' object has no attribute 'linear_search'`  
**Root Cause**: `linear_search` was missing from PerformanceService  
**Fixed In**: `performance_service.py`  
**Solution**: Added `linear_search()` static method

### 5. ✅ FastAPI Deprecation Warnings (FIXED)
**Symptom**: `on_event is deprecated, use lifespan event handlers instead`  
**Root Cause**: Used old `@app.on_event()` decorators  
**Fixed In**: `main.py`  
**Solution**: Replaced with modern `lifespan` context manager

---

## 📋 PROJECT QUICK FACTS

### Technology Stack
- **Backend**: FastAPI (Python), Uvicorn
- **Frontend**: HTML5, CSS3, JavaScript (Netflix theme)
- **Architecture**: MVC with REST API
- **Testing**: pytest (40 tests, 100% passing)

### Key Files
```
backend/main.py                    # FastAPI app (uses lifespan events!)
backend/models/hash_table.py       # Hash table implementation
backend/models/priority_queue.py   # Priority queue implementation
backend/services/*.py              # Business logic layer
backend/controllers/*.py           # REST API endpoints
frontend/index.html                # Netflix-styled UI
frontend/js/app.js                 # Frontend logic
tests/test_*.py                    # Unit tests
```

### Server
- **Port**: 8000
- **Frontend**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Start**: `python backend/main.py` or `start_server.bat`

---

## ⚠️ COMMON GOTCHAS

### Hash Table Global Instance
```python
# Global singleton pattern in controller
ht_service: HashTableService = None

# Initialize creates NEW instance (destroys old data!)
@router.post("/init")
async def initialize_hash_table(...):
    global ht_service
    ht_service = HashTableService(...)  # ← Replaces existing!
```

**Impact**: User loses all data if they click "Initialize" after adding data  
**Mitigation**: Warning dialog added in frontend

### Bulk Insert Auto-Initialization
```javascript
// Bulk insert checks if table exists first
try {
    const stats = await apiRequest('/hashtable/statistics', 'GET');
    // Table exists, don't reinitialize!
} catch {
    // Doesn't exist, create it
    await apiRequest('/hashtable/init', 'POST', {...});
}
```

**Impact**: Won't destroy existing data when bulk inserting  
**User Benefit**: Can mix single and bulk inserts freely

### API Response Keys
```python
# Hash table search returns:
{
    "found": bool,        # ← Use this, NOT "success"!
    "key": str,
    "value": Any,
    "execution_time_ms": float
}

# Other operations return:
{
    "success": bool,      # ← These use "success"
    "message": str,
    "execution_time_ms": float
}
```

**Rule**: Search uses `found`, everything else uses `success`

---

## 🔍 KEY IMPLEMENTATION DETAILS

### Hash Table
- **Collision Strategies**: Chaining (linked lists) or Linear Probing (open addressing)
- **Hash Function**: `hash(key) % capacity`
- **Capacity**: Default 101 (prime number)
- **Performance**: O(1) average search/insert

### Priority Queue
- **Implementation**: Binary heap (array-based)
- **Types**: Max heap or Min heap
- **Parent**: `(i - 1) // 2`
- **Left Child**: `2 * i + 1`
- **Right Child**: `2 * i + 2`
- **Performance**: O(log n) insert/extract

### Performance Comparison
- **Hash Table**: O(1) - direct access via hash
- **Linear Search**: O(n) - checks every item
- **Speedup**: Typically 50-100x for 100 items
- **Linear Search Location**: `PerformanceService.linear_search()` (NOT in HashTableService!)

---

## 🧪 TESTING

### Run Tests
```bash
python -m pytest tests/ -v
```

### Test Results
- **Total**: 40 tests
- **Hash Table**: 19 tests (chaining + linear probing)
- **Priority Queue**: 21 tests (max heap + min heap)
- **Status**: All passing ✅
- **Time**: < 1 second

### Test Structure
```python
# Hash table tests
tests/test_hash_table.py
- TestHashTableChaining (12 tests)
- TestHashTableLinearProbing (7 tests)

# Priority queue tests
tests/test_priority_queue.py
- TestMaxHeap (15 tests)
- TestMinHeap (6 tests)
```

---

## 🎨 FRONTEND

### Netflix Theme Colors
```css
--netflix-red: #E50914
--netflix-black: #141414
--netflix-dark-gray: #181818
--netflix-gray: #2F2F2F
--netflix-white: #FFFFFF
```

### Key Features
- Dark theme with red accents
- Real-time console logging
- Color-coded messages (green=success, red=error, blue=info, orange=warning)
- Smooth animations and hover effects
- Warning dialogs for destructive actions

### Console Log Function
```javascript
logToConsole(message, type)
// type: 'info', 'success', 'error', 'warning'
```

---

## 🔧 MODIFICATION GUIDE

### Adding New Hash Table Operation

1. **Model** (`models/hash_table.py`):
```python
def new_operation(self, key: Any) -> Any:
    # Implementation
    return result
```

2. **Service** (`services/hash_table_service.py`):
```python
def new_operation(self, key: Any) -> Dict[str, Any]:
    start_time = time.perf_counter()
    result = self.hash_table.new_operation(key)
    end_time = time.perf_counter()
    return {
        "success": True,
        "result": result,
        "execution_time_ms": (end_time - start_time) * 1000
    }
```

3. **Controller** (`controllers/hash_table_controller.py`):
```python
@router.post("/new-operation")
async def new_operation(key: str):
    global ht_service
    if ht_service is None:
        ht_service = HashTableService()
    return ht_service.new_operation(key)
```

4. **Frontend** (`js/app.js`):
```javascript
async function hashTableNewOperation() {
    const result = await apiRequest('/hashtable/new-operation', 'POST', {key});
    logToConsole(result.message, 'success');
}
```

---

## 🐛 DEBUGGING TIPS

### Check Logs
```bash
# View today's log
cat logs/app_YYYYMMDD.log

# Watch logs in real-time
tail -f logs/app_YYYYMMDD.log
```

### Common Error Patterns

**KeyError: 'success'**
- Check if you're using correct key (`found` for search, `success` for others)

**AttributeError: 'X' object has no attribute 'Y'**
- Method name mismatch (check service vs controller naming)
- Missing method implementation

**500 Internal Server Error**
- Check backend logs for traceback
- Usually a Python exception in service/model

**Data Not Found After Insert**
- Check if user clicked "Initialize" (destroys data)
- Check if correct instance is being used

---

## 📊 PERFORMANCE EXPECTATIONS

### Hash Table
- Insert: ~0.02 ms
- Search: ~0.001 ms (O(1))
- Delete: ~0.01 ms
- Bulk Insert (100): ~0.5 ms

### Priority Queue
- Insert: ~0.01 ms (O(log n))
- Extract: ~0.01 ms (O(log n))
- Peek: ~0.0001 ms (O(1))
- Search: ~0.05 ms (O(n) - linear)

### Performance Comparison
- Dataset: 100 items
- Hash table search: ~0.001 ms per search
- Linear search: ~0.09 ms per search
- **Speedup: ~90x faster**

---

## 🚀 QUICK PROBLEM SOLVER

### Problem: Tests Failing
```bash
# Check if dependencies installed
pip list | grep -E "fastapi|uvicorn|pytest"

# Reinstall if needed
pip install -r requirements.txt --force-reinstall

# Run tests with verbose output
python -m pytest tests/ -v --tb=short
```

### Problem: Server Won't Start
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Kill process if needed
taskkill /F /PID <PID>

# Try different port
uvicorn backend.main:app --port 8001
```

### Problem: Frontend Not Loading
1. Verify server is running: http://localhost:8000/api/health
2. Check browser console (F12) for errors
3. Clear browser cache (Ctrl+F5)
4. Check if `frontend/` directory exists

### Problem: Search Not Working
1. Did user click "Initialize" after adding data? (This destroys data!)
2. Check if using correct key: `result['found']` not `result['success']`
3. Verify hash table has data: GET `/api/hashtable/statistics`

---

## 🎯 BEST PRACTICES

### When Modifying Code

1. **Always check existing tests**: Run `pytest` after changes
2. **Add logging**: Use `logger.info()`, `logger.debug()`, etc.
3. **Return execution time**: Include `execution_time_ms` in responses
4. **Use type hints**: FastAPI/Pydantic work better with types
5. **Update AGENT.md**: Document new bugs/fixes here!

### When Helping Users

1. **Check if bug is already fixed**: Read this file first!
2. **Restart server**: Most fixes require server restart
3. **Clear data**: Sometimes need fresh start (click "Initialize")
4. **Check browser console**: F12 shows frontend errors
5. **Verify API health**: http://localhost:8000/api/health

---

## 📚 DOCUMENTATION STRUCTURE

### For Users/Developers
- **README.md**: Comprehensive guide (main file)
- **API.md**: API endpoint documentation
- **ARCHITECTURE.md**: System design details

### For AI Agents
- **AGENT.md**: This file (read first!)
- Contains all critical information, bugs, fixes

### Bug Documentation (Reference Only)
- Multiple fix docs exist but info is consolidated here
- Read AGENT.md instead of individual fix files

---

## ✅ VERIFICATION CHECKLIST

Before reporting a bug as new:
- [ ] Is it listed in "CRITICAL BUGS ALREADY FIXED" section?
- [ ] Has the server been restarted after code changes?
- [ ] Are all 40 tests passing? (`pytest tests/ -v`)
- [ ] Is the correct API response key being used?
- [ ] Does the method exist in the correct service/controller?

---

## 🔄 COMMON USER WORKFLOWS

### Workflow 1: Test Hash Table
1. Open http://localhost:8000
2. Go to "Hash Table" tab
3. Click "Initialize Hash Table"
4. Insert some items (single or bulk)
5. Search for items
6. View statistics

### Workflow 2: Performance Comparison
1. Go to "Performance Comparison" tab
2. Set dataset size (e.g., 100)
3. Set search count (e.g., 50)
4. Click "Run Comparison"
5. See speedup (typically 50-100x)

### Workflow 3: Priority Queue
1. Go to "Priority Queue" tab
2. Select heap type (max/min)
3. Click "Initialize Priority Queue"
4. Insert items with priorities
5. Extract or peek at top item
6. View statistics

---

## 🎓 KEY CONCEPTS

### Hash Table Collision Strategies

**Chaining**:
- Uses linked lists at each index
- Can exceed load factor 1.0
- Better for high load factors
- Extra memory for pointers

**Linear Probing**:
- Finds next available slot
- Max load factor 1.0 (table size)
- Better cache performance
- Clustering issues

### Priority Queue Heap Types

**Max Heap**:
- Parent ≥ children
- Extract returns highest priority
- Use for "highest priority first"

**Min Heap**:
- Parent ≤ children
- Extract returns lowest priority
- Use for "lowest priority first"

---

## 💾 DATA PERSISTENCE

**WARNING**: All data is stored in memory only!
- Restarting server = data lost
- No database or file storage
- Each session starts fresh

---

## 🆘 EMERGENCY FIXES

### Server Crashes on Startup
```python
# Check main.py for syntax errors
python -c "import backend.main"

# Check if lifespan is properly defined
# Should use @asynccontextmanager, NOT @app.on_event
```

### All Tests Failing
```bash
# Check Python version (need 3.7+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check if pytest is installed
pytest --version
```

### Frontend Console Errors
```javascript
// Check if API_BASE_URL is correct
const API_BASE_URL = 'http://localhost:8000/api';

// Check if server is running
fetch('http://localhost:8000/api/health')
```

---

**🤖 AI AGENT NOTE**: This file contains everything you need to know about this project. Read it first before making changes or helping users. All major bugs are already fixed - check the CRITICAL BUGS section!

---

*Last Updated: December 15, 2025*  
*Version: 1.0.0*  
*Status: ✅ All Systems Operational*

