# agents/basic_chatbot/state.py
from typing import Annotated, Optional
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from .schema import ChatResponse

class BasicChatbotState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    structured_output: Optional[ChatResponse]
