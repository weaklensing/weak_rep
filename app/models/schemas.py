from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    model: Optional[str] = None
    temperature: float = 0.7
    max_tokens: Optional[int] = None


class ChatResponse(BaseModel):
    content: str
    model: str
    usage: Optional[Dict[str, Any]] = None


class KnowledgeRequest(BaseModel):
    collection_name: str
    documents: List[str]
    metadatas: Optional[List[Dict[str, Any]]] = None


class KnowledgeQuery(BaseModel):
    collection_name: str
    query: str
    n_results: int = 5


class KnowledgeResponse(BaseModel):
    documents: List[str]
    metadatas: List[Dict[str, Any]]
    distances: List[float]


class MCPRequest(BaseModel):
    server_name: str
    tool_name: str
    args: Dict[str, Any]
