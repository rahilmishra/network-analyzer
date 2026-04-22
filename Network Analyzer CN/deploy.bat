@echo off
echo 🚀 Starting Network Analyzer (Deployment Mode)...
echo.

echo 📦 Activating virtual environment...
call .\.venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo 🌐 Installing Playwright browsers (if needed)...
playwright install chromium
if %errorlevel% neq 0 (
    echo ⚠️  Playwright install failed, but continuing...
)

echo.
echo 🔧 Starting backend server on port 8003...
start "Backend Server" cmd /k "python backend.py"

echo ⏳ Waiting 5 seconds for backend to initialize...
timeout /t 5 /nobreak > nul

echo.
echo 🌍 Starting frontend server on port 8002...
start "Frontend Server" cmd /k "python -m http.server 8002"

echo.
echo ✅ Deployment complete!
echo.
echo 🌐 Access URLs:
echo    - Local: http://localhost:8002/
echo    - Network: http://[YOUR_IP]:8002/
echo.
echo 📝 To find your IP: run 'ipconfig' in a new terminal
echo.
echo ⚠️  Keep server windows open while using the app
echo 🛑 Press Ctrl+C in server windows to stop
echo.
pause