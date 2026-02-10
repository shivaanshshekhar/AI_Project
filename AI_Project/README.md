# AI Chatbot Application

A modern chatbot application built with FastAPI backend and vanilla HTML/CSS/JavaScript frontend.

## Features

- 🚀 **Free Trial**: Try the chatbot without signing up
- 👤 **User Authentication**: Sign up and login to save chat history
- 💬 **Real-time Chat**: Interactive chat interface with typing indicators
- 🎨 **Modern UI**: Clean, responsive design
- 🔒 **Session Management**: Secure session handling
- 📝 **Chat History**: Persistent chat history for registered users
- 🔌 **LLM Ready**: Designed for easy integration with AI models

## Project Structure

```
AI_Project/
│
├── README.md
├── .env
│
└── backend/
    ├── main.py              # FastAPI application
    ├── requirements.txt     # Python dependencies
    │
    ├── ui/
    │   └── templates/       # HTML templates
    │       ├── base.html    # Base template
    │       ├── index.html   # Landing page
    │       ├── signup.html  # Signup page
    │       ├── login.html   # Login page
    │       └── chat.html    # Chat interface
    │
    ├── api/
    │   └── chat.py         # Chat API endpoints (planned)
    │
    ├── agents/             # AI agents (for future LLM integration)
    │   ├── intent_agent.py
    │   ├── retrieval_agent.py
    │   ├── answer_agent.py
    │   ├── guardrail_agent.py
    │   └── verifier_agent.py
    │
    ├── graph/
    │   └── agent_graph.py  # Agent orchestration
    │
    ├── tools/
    │   ├── vector_search.py
    │   ├── file_loader.py
    │   └── vector_store/   # Vector database integration
    │
    ├── memory/
    │   ├── buffer_memory.py
    │   └── summary_memory.py
    │
    ├── policies/
    │   ├── system_policy.txt
    │   └── company_policy.md
    │
    ├── db/
    │   └── database.py     # Database configuration
    │
    ├── core/
    │   ├── orchestrator.py
    │   ├── policy_loader.py
    │   └── config.py
    │
    └── storage/
        ├── uploads/
        ├── processed/
        └── vector_store/
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the project**

2. **Navigate to the backend directory**
   ```bash
   cd AI_Project/backend
   ```

3. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Mac/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables**
   - Edit the `.env` file in the root directory
   - Update the `SECRET_KEY` for production use

### Running the Application

1. **Start the FastAPI server**
   ```bash
   python main.py
   ```
   
   Or use uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access the application**
   - Open your browser and navigate to: `http://localhost:8000`
   - API documentation available at: `http://localhost:8000/docs`

## Usage

### Free Trial
1. Visit the home page
2. Click "Try Free Now"
3. Start chatting immediately

### Sign Up
1. Click "Sign Up" from the navigation
2. Fill in your details
3. Start chatting with saved history

### Login
1. Click "Login" from the navigation
2. Enter your credentials
3. Access your previous conversations

## API Endpoints

### Public Endpoints
- `GET /` - Landing page
- `GET /signup` - Signup page
- `GET /login` - Login page
- `GET /chat` - Chat interface

### API Endpoints
- `POST /api/signup` - Create new user account
- `POST /api/login` - User login
- `POST /api/chat` - Send chat message
- `GET /api/chat/history/{session_id}` - Get chat history
- `GET /api/health` - Health check

## Current Features

### ✅ Implemented
- FastAPI backend with routing
- HTML/CSS frontend with responsive design
- User authentication (signup/login)
- Session management
- Chat interface with message history
- Typing indicators
- Auto-scrolling messages
- Suggested prompts
- Dummy AI responses

### 🔄 Ready for Integration
- LLM integration (OpenAI, Anthropic, etc.)
- Vector store integration (ChromaDB, FAISS)
- Database integration (SQLite, PostgreSQL)
- Advanced agent system
- RAG (Retrieval Augmented Generation)
- File uploads and processing
- Policy enforcement

## Integrating an LLM

To integrate a real LLM (like OpenAI or Anthropic):

1. **Install the LLM SDK**
   ```bash
   pip install openai
   # or
   pip install anthropic
   ```

2. **Add API key to .env**
   ```
   OPENAI_API_KEY=your-api-key
   # or
   ANTHROPIC_API_KEY=your-api-key
   ```

3. **Update the `get_dummy_response()` function in main.py**
   ```python
   import openai
   
   def get_llm_response(message: str) -> str:
       response = openai.ChatCompletion.create(
           model="gpt-3.5-turbo",
           messages=[{"role": "user", "content": message}]
       )
       return response.choices[0].message.content
   ```

4. **Replace the dummy function call**
   ```python
   # In the /api/chat endpoint
   bot_response = get_llm_response(chat_data.message)
   ```

## Security Considerations

⚠️ **For Production Use:**

1. **Password Hashing**: Implement proper password hashing (bcrypt, argon2)
2. **HTTPS**: Use HTTPS in production
3. **Secret Key**: Generate a strong, random secret key
4. **CORS**: Configure CORS properly
5. **Rate Limiting**: Add rate limiting for API endpoints
6. **Input Validation**: Enhance input validation
7. **SQL Injection**: Use proper database ORM
8. **Session Security**: Implement secure session management

## Development

### Adding New Features

1. **Database Integration**: See `backend/db/database.py`
2. **Agent System**: See `backend/agents/`
3. **Vector Store**: See `backend/tools/vector_store/`
4. **Custom Policies**: Add to `backend/policies/`

### Extending the Frontend

All templates are in `backend/ui/templates/`:
- Modify `base.html` for global changes
- Add new pages by extending `base.html`
- CSS is embedded in templates (can be extracted to static files)

## Troubleshooting

### Port Already in Use
```bash
# Change port in .env or run with different port
uvicorn main:app --port 8001
```

### Module Not Found
```bash
# Make sure virtual environment is activated and dependencies are installed
pip install -r requirements.txt
```

## License

MIT License - feel free to use this project for learning and development.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Future Enhancements

- [ ] Persistent database storage
- [ ] File upload support
- [ ] Voice input/output
- [ ] Multi-language support
- [ ] Dark mode
- [ ] Export chat history
- [ ] Advanced analytics
- [ ] Mobile app
- [ ] WebSocket for real-time updates
- [ ] Admin dashboard

## Support

For issues or questions, please open an issue in the repository.
