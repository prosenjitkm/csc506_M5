@echo off
echo ========================================
echo Data Structures API Server
echo ========================================
echo.
echo Starting FastAPI server...
echo Frontend: http://localhost:8000
echo API Docs: http://localhost:8000/api/docs
echo.
echo Status: No deprecation warnings (Fixed!)
echo.
cd /d "%~dp0backend"
python main.py
pause

