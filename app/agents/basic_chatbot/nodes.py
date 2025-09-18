# agents/basic_chatbot/nodes.py
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import ToolNode
from .tools import get_weather, calculate
from .state import BasicChatbotState
from .schema import ChatResponse

tools = [get_weather, calculate]
llm_base = init_chat_model("google_genai:gemini-2.5-flash")
llm_with_tools = llm_base.bind_tools(tools)
llm_structured = llm_base.with_structured_output(ChatResponse)

tool_node = ToolNode(tools)

async def agent_node(state: BasicChatbotState) -> dict:
    """Main agent - handles conversation and tool calls"""
    return {"messages": [await llm_with_tools.ainvoke(state["messages"])]}

async def formatter_node(state: BasicChatbotState) -> dict:
    """Final formatter - converts conversation to structured response"""
    messages = state["messages"]
    structured_response = await llm_structured.ainvoke(messages)
    return {"structured_output": structured_response}
