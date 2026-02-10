# LLM Integration Guide

This guide explains how to integrate a Large Language Model (LLM) into the chatbot application.

## Supported LLM Providers

The application is designed to work with:
- OpenAI (GPT-3.5, GPT-4)
- Anthropic (Claude)
- Any other LLM with a Python SDK

## Integration Steps

### 1. Install LLM SDK

Choose your provider and install the SDK:

```bash
# For OpenAI
pip install openai

# For Anthropic
pip install anthropic

# For LangChain (supports multiple providers)
pip install langchain langchain-openai langchain-anthropic
```

### 2. Add API Key to .env

Edit the `.env` file in the project root:

```env
# For OpenAI
OPENAI_API_KEY=sk-your-api-key-here

# For Anthropic
ANTHROPIC_API_KEY=sk-ant-your-api-key-here
```

### 3. Create LLM Service

Create a new file `backend/core/llm_service.py`:

```python
"""
LLM Service - Handles interactions with Language Models
"""

import os
from typing import Optional, List, Dict
from core.config import settings


class LLMService:
    """Service for interacting with LLMs"""
    
    def __init__(self, provider: str = "openai"):
        self.provider = provider
        self._setup_client()
    
    def _setup_client(self):
        """Initialize the LLM client based on provider"""
        if self.provider == "openai":
            from openai import OpenAI
            self.client = OpenAI(api_key=settings.openai_api_key)
            self.model = "gpt-3.5-turbo"
        
        elif self.provider == "anthropic":
            from anthropic import Anthropic
            self.client = Anthropic(api_key=settings.anthropic_api_key)
            self.model = "claude-3-sonnet-20240229"
        
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    async def generate_response(
        self, 
        message: str, 
        history: Optional[List[Dict]] = None,
        system_prompt: Optional[str] = None
    ) -> str:
        """
        Generate a response using the LLM
        
        Args:
            message: The user's message
            history: Previous conversation history
            system_prompt: Optional system prompt
            
        Returns:
            The LLM's response
        """
        
        if self.provider == "openai":
            return await self._generate_openai(message, history, system_prompt)
        elif self.provider == "anthropic":
            return await self._generate_anthropic(message, history, system_prompt)
    
    async def _generate_openai(
        self, 
        message: str, 
        history: Optional[List[Dict]] = None,
        system_prompt: Optional[str] = None
    ) -> str:
        """Generate response using OpenAI"""
        
        messages = []
        
        # Add system prompt
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        else:
            messages.append({
                "role": "system", 
                "content": "You are a helpful AI assistant."
            })
        
        # Add conversation history
        if history:
            for msg in history:
                messages.append({
                    "role": "user" if msg["type"] == "user" else "assistant",
                    "content": msg["content"]
                })
        
        # Add current message
        messages.append({"role": "user", "content": message})
        
        # Generate response
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
    
    async def _generate_anthropic(
        self, 
        message: str, 
        history: Optional[List[Dict]] = None,
        system_prompt: Optional[str] = None
    ) -> str:
        """Generate response using Anthropic Claude"""
        
        messages = []
        
        # Add conversation history
        if history:
            for msg in history:
                messages.append({
                    "role": "user" if msg["type"] == "user" else "assistant",
                    "content": msg["content"]
                })
        
        # Add current message
        messages.append({"role": "user", "content": message})
        
        # Generate response
        response = self.client.messages.create(
            model=self.model,
            max_tokens=500,
            system=system_prompt or "You are a helpful AI assistant.",
            messages=messages
        )
        
        return response.content[0].text


# Global instance
llm_service = None

def get_llm_service(provider: str = "openai") -> LLMService:
    """Get or create LLM service instance"""
    global llm_service
    if llm_service is None:
        llm_service = LLMService(provider)
    return llm_service
```

### 4. Update main.py

Replace the dummy response function in `main.py`:

```python
# Add at the top of main.py
from core.llm_service import get_llm_service

# Replace get_dummy_response() function
async def get_llm_response(message: str, session_id: str) -> str:
    """Generate response using LLM"""
    try:
        # Get LLM service (will use provider from config)
        llm = get_llm_service()
        
        # Get conversation history
        history = []
        if session_id in chat_history:
            history = [
                {
                    "type": "user" if i % 2 == 0 else "assistant",
                    "content": msg
                }
                for entry in chat_history[session_id]
                for i, msg in enumerate([entry["user_message"], entry["bot_message"]])
            ][-10:]  # Last 10 messages
        
        # Generate response
        response = await llm.generate_response(message, history)
        return response
    
    except Exception as e:
        print(f"LLM Error: {e}")
        # Fallback to dummy response
        return get_dummy_response(message)
```

Update the chat endpoint:

```python
@app.post("/api/chat", response_model=ChatResponse)
async def chat(chat_data: ChatMessage):
    """Handle chat messages"""
    session = sessions_db.get(chat_data.session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid session"
        )
    
    if chat_data.session_id not in chat_history:
        chat_history[chat_data.session_id] = []
    
    # Generate response using LLM
    bot_response = await get_llm_response(chat_data.message, chat_data.session_id)
    
    timestamp = datetime.now().isoformat()
    chat_entry = {
        "user_message": chat_data.message,
        "bot_message": bot_response,
        "timestamp": timestamp
    }
    chat_history[chat_data.session_id].append(chat_entry)
    
    return ChatResponse(**chat_entry)
```

### 5. Test the Integration

Start the server and test:

```bash
python main.py
```

Visit `http://localhost:8000/chat` and start chatting!

## Advanced Features

### Streaming Responses

For real-time streaming responses:

```python
from fastapi.responses import StreamingResponse

@app.post("/api/chat/stream")
async def chat_stream(chat_data: ChatMessage):
    """Stream chat responses"""
    
    async def generate():
        llm = get_llm_service()
        # Implement streaming logic here
        async for chunk in llm.stream_response(chat_data.message):
            yield f"data: {chunk}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")
```

### Custom System Prompts

Load custom prompts from `backend/policies/`:

```python
from core.policy_loader import load_policy

system_prompt = load_policy("system_policy.txt")
response = await llm.generate_response(
    message, 
    history, 
    system_prompt=system_prompt
)
```

### Context Management

Use the memory modules for better context:

```python
from memory.buffer_memory import BufferMemory

memory = BufferMemory(max_size=10)
memory.add_message("user", user_message)
memory.add_message("assistant", bot_response)

context = memory.get_context()
```

## Troubleshooting

### API Key Errors
- Ensure the API key is correctly set in `.env`
- Check that the key has proper permissions
- Verify the key is for the correct provider

### Rate Limiting
- Implement rate limiting in your application
- Use exponential backoff for retries
- Consider caching responses

### Cost Management
- Set token limits for responses
- Monitor API usage
- Implement user quotas

## Best Practices

1. **Error Handling**: Always have fallback responses
2. **Logging**: Log all LLM interactions for debugging
3. **Caching**: Cache common responses
4. **Security**: Never expose API keys in client-side code
5. **Testing**: Test with various inputs before deployment

## Next Steps

- Implement RAG with vector stores
- Add function calling for tool use
- Implement multi-agent workflows
- Add conversation memory persistence
