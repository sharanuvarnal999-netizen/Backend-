from pydantic import BaseModel
from typing import List, Optional


class Message(BaseModel):
    role: str
    content: str
    type: Optional[str] = None


class QueryRequest(BaseModel):
    session_id: str
    user_message: str
    conversation_history: Optional[List[Message]] = []