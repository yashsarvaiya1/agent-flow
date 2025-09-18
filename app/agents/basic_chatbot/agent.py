# agents/basic_chatbot/agent.py
from fastapi import APIRouter
from .schema import ChatRequest, ChatResponse
from .graph import create_chatbot_graph
from langchain_core.messages import convert_to_messages

chatbot_graph = create_chatbot_graph()
router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_agent(request: ChatRequest) -> ChatResponse:
    """Chat with basic chatbot agent with tools and structured output"""
    
    # Convert to LangChain messages
    lc_messages = convert_to_messages([
        {"role": msg.role, "content": msg.content} 
        for msg in request.messages
    ])
    
    # Run the graph
    result = await chatbot_graph.ainvoke({
        "messages": lc_messages,
        "structured_output": None
    })
    
    # Return the structured output created by formatter_node
    return result["structured_output"]
