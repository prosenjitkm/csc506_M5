# 🚀 Quick Start Guide - Data Structures Project

## Access URLs
- **Frontend (Netflix UI)**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/api/health

---

## Starting the Server

### Option 1: Double-click Batch File (Easiest)
1. Navigate to `C:\Users\prose\IdeaProjects\csc506_M5\`
2. Double-click `start_server.bat`
3. Server will start automatically
4. Open browser to http://localhost:8000

### Option 2: Command Line
```bash
cd C:\Users\prose\IdeaProjects\csc506_M5\backend
python main.py
```

---

## Running Tests

```bash
cd C:\Users\prose\IdeaProjects\csc506_M5
python -m pytest tests/ -v
```

**Expected Result**: 40 tests passed ✅

---

## Using the Application

### Hash Table Tab
1. **Initialize**: Set capacity and collision strategy, click "Initialize"
2. **Insert**: Enter key and value, click "Insert"
3. **Search**: Enter key to search for
4. **Delete**: Enter key to delete
5. **Bulk Insert**: Enter number of items (e.g., 100) for bulk insert
6. **View Stats**: Click "Refresh Statistics" to see metrics

### Priority Queue Tab
1. **Initialize**: Select heap type (Max/Min), click "Initialize"
2. **Insert**: Enter value and priority, click "Insert"
3. **Extract**: Remove highest/lowest priority item
4. **Peek**: View top item without removing
5. **Bulk Insert**: Add multiple items at once

### Performance Comparison Tab
1. Enter dataset size (e.g., 100)
2. Enter number of searches (e.g., 50)
3. Select collision strategy
4. Click "Run Performance Test"
5. View speedup factor and detailed metrics

---

## Features Highlights

### Netflix-Style UI ✨
- Dark theme with red accents
- Smooth animations and transitions
- Responsive cards with hover effects
- Real-time console logging

### Data Structure Operations 🗂️
- **Hash Table**: Insert, search, delete with collision handling
- **Priority Queue**: Heap-based priority management
- **Performance**: Real-time execution time tracking

### Testing & Validation ✅
- 40 comprehensive unit tests
- Performance benchmarking
- Error handling and validation
- Detailed logging

---

## Troubleshooting

### Server Won't Start
1. Check if Python is installed: `python --version`
2. Ensure dependencies installed: `pip install -r requirements.txt`
3. Check if port 8000 is available: `netstat -ano | findstr :8000`

### Tests Failing
1. Ensure virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
3. Check Python version (3.7+ required)

### Frontend Not Loading
1. Verify server is running at http://localhost:8000
2. Check browser console for errors (F12)
3. Clear browser cache and reload

---

## Project Structure
```
csc506_M5/
├── backend/           # FastAPI backend
├── frontend/          # Netflix-styled UI
├── tests/             # Unit tests (40 tests)
├── docs/              # Documentation
├── logs/              # Application logs
└── start_server.bat   # Server startup script
```

---

## Quick Commands Cheatsheet

```bash
# Start server
python backend/main.py

# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_hash_table.py -v
python -m pytest tests/test_priority_queue.py -v

# Check test coverage
python -m pytest tests/ -v --tb=short
```

---

## What's Working ✅

✅ All 40 unit tests passing
✅ FastAPI server running smoothly
✅ Netflix-styled frontend with dark theme
✅ REST API endpoints fully functional
✅ Real-time performance metrics
✅ Interactive console logging
✅ Responsive design
✅ Comprehensive error handling

---

## Next Steps

1. **Start the server** using `start_server.bat`
2. **Open browser** to http://localhost:8000
3. **Try operations** in Hash Table tab
4. **Test priority queue** functionality
5. **Run performance comparison**
6. **View API docs** at http://localhost:8000/api/docs

---

*Ready to demonstrate! 🎉*

