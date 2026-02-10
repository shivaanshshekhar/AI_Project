from fastapi import FastAPI, Request, Depends, HTTPException, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime
import secrets

app = FastAPI(title="AI Chatbot Application")

# Templates
templates = Jinja2Templates(directory="ui/templates")

# In-memory storage (replace with database later)
users_db = {}
sessions_db = {}
chat_history = {}

# Models
class SignupRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

class ChatMessage(BaseModel):
    message: str
    session_id: str

class ChatResponse(BaseModel):
    user_message: str
    bot_message: str
    timestamp: str

# Dummy AI responses (replace with actual LLM later)
DUMMY_RESPONSES = [
    "That's an interesting question! Let me think about that...",
    "I understand what you're asking. Here's what I think...",
    "Great question! Based on my knowledge...",
    "Let me help you with that. Here's my suggestion...",
    "I see what you mean. Let me break this down for you...",
]

def get_dummy_response(message: str) -> str:
    """Generate dummy response - replace with LLM later"""
    import random
    return f"{random.choice(DUMMY_RESPONSES)} You asked: '{message}'"

# Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the home/landing page with free use option"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    """Render signup page"""
    return templates.TemplateResponse("signup.html", {"request": request})

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Render login page"""
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/chat", response_class=HTMLResponse)
async def chat_page(request: Request, session_id: Optional[str] = None):
    """Render chat interface"""
    if not session_id:
        # Create temporary session for free users
        session_id = secrets.token_urlsafe(16)
        sessions_db[session_id] = {
            "user": "guest",
            "created_at": datetime.now().isoformat(),
            "is_guest": True
        }
    
    return templates.TemplateResponse("chat.html", {
        "request": request,
        "session_id": session_id
    })

# API Endpoints
@app.post("/api/signup")
async def signup(signup_data: SignupRequest):
    """Handle user signup"""
    if signup_data.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    users_db[signup_data.email] = {
        "username": signup_data.username,
        "email": signup_data.email,
        "password": signup_data.password,  # Hash in production!
        "created_at": datetime.now().isoformat()
    }
    
    # Create session
    session_id = secrets.token_urlsafe(16)
    sessions_db[session_id] = {
        "user": signup_data.email,
        "created_at": datetime.now().isoformat(),
        "is_guest": False
    }
    
    return {
        "message": "Signup successful",
        "session_id": session_id,
        "redirect": f"/chat?session_id={session_id}"
    }

@app.post("/api/login")
async def login(login_data: LoginRequest):
    """Handle user login"""
    user = users_db.get(login_data.email)
    
    if not user or user["password"] != login_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    # Create session
    session_id = secrets.token_urlsafe(16)
    sessions_db[session_id] = {
        "user": login_data.email,
        "created_at": datetime.now().isoformat(),
        "is_guest": False
    }
    
    return {
        "message": "Login successful",
        "session_id": session_id,
        "redirect": f"/chat?session_id={session_id}"
    }

@app.post("/api/chat", response_model=ChatResponse)
async def chat(chat_data: ChatMessage):
    """Handle chat messages"""
    session = sessions_db.get(chat_data.session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid session"
        )
    
    # Get or create chat history for this session
    if chat_data.session_id not in chat_history:
        chat_history[chat_data.session_id] = []
    
    # Generate response (replace with actual LLM later)
    bot_response = get_dummy_response(chat_data.message)
    
    # Store in history
    timestamp = datetime.now().isoformat()
    chat_entry = {
        "user_message": chat_data.message,
        "bot_message": bot_response,
        "timestamp": timestamp
    }
    chat_history[chat_data.session_id].append(chat_entry)
    
    return ChatResponse(**chat_entry)

@app.get("/api/chat/history/{session_id}")
async def get_chat_history(session_id: str):
    """Get chat history for a session"""
    session = sessions_db.get(session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid session"
        )
    
    return {
        "history": chat_history.get(session_id, []),
        "session": session
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
