@echo off
echo 🚀 Starting AI Chatbot Application...
echo.

cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -q -r requirements.txt

REM Start the application
echo.
echo ✅ Starting FastAPI server...
echo 🌐 Application will be available at: http://localhost:8000
echo 📚 API documentation at: http://localhost:8000/docs
echo.
echo Press CTRL+C to stop the server
echo.

python main.py
