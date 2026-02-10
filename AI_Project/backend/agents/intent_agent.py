"""
Intent Agent - Recognizes user intent from messages.

This agent will classify user messages into different intents
to help route them to appropriate handling logic.
"""

from typing import Dict, Any, List
from enum import Enum


class IntentType(Enum):
    """Possible user intents"""
    QUESTION = "question"
    COMMAND = "command"
    GREETING = "greeting"
    FAREWELL = "farewell"
    SMALL_TALK = "small_talk"
    FEEDBACK = "feedback"
    COMPLAINT = "complaint"
    UNKNOWN = "unknown"


class IntentAgent:
    """
    Agent responsible for recognizing user intent.
    
    Future implementation will use:
    - LLM-based classification
    - Pattern matching
    - Machine learning models
    """
    
    def __init__(self):
        """Initialize the intent agent"""
        self.intent_history = []
    
    async def recognize(self, message: str) -> Dict[str, Any]:
        """
        Recognize the intent of a user message.
        
        Args:
            message: The user's input message
            
        Returns:
            Dict containing intent type and confidence
        """
        
        # TODO: Implement actual intent recognition
        # This is a placeholder implementation
        
        message_lower = message.lower()
        
        # Simple keyword-based intent recognition (replace with LLM)
        if any(word in message_lower for word in ["hello", "hi", "hey"]):
            intent = IntentType.GREETING
            confidence = 0.95
        elif any(word in message_lower for word in ["bye", "goodbye", "see you"]):
            intent = IntentType.FAREWELL
            confidence = 0.95
        elif "?" in message:
            intent = IntentType.QUESTION
            confidence = 0.7
        else:
            intent = IntentType.UNKNOWN
            confidence = 0.5
        
        result = {
            "intent": intent.value,
            "confidence": confidence,
            "message": message,
            "metadata": {
                "length": len(message),
                "has_question_mark": "?" in message
            }
        }
        
        self.intent_history.append(result)
        return result
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Get the history of recognized intents"""
        return self.intent_history
    
    def clear_history(self):
        """Clear the intent history"""
        self.intent_history = []


# Example usage (for testing)
if __name__ == "__main__":
    import asyncio
    
    async def test():
        agent = IntentAgent()
        
        test_messages = [
            "Hello!",
            "What is the weather today?",
            "Goodbye",
            "This is a random message"
        ]
        
        for msg in test_messages:
            result = await agent.recognize(msg)
            print(f"Message: {msg}")
            print(f"Intent: {result['intent']} (confidence: {result['confidence']})")
            print()
    
    asyncio.run(test())
