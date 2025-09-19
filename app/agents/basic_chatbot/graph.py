# agents/basic_chatbot/graph.py
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition
from .state import BasicChatbotState
from .nodes import agent_node, tool_node, formatter_node


def create_chatbot_graph():
    graph = StateGraph(BasicChatbotState)

    graph.add_node("agent", agent_node)
    graph.add_node("tools", tool_node)
    graph.add_node("formatter", formatter_node)

    graph.add_edge(START, "agent")
    graph.add_conditional_edges(
        "agent", tools_condition, {"tools": "tools", END: "formatter"}
    )
    graph.add_edge("tools", "formatter")
    graph.add_edge("formatter", END)

    return graph.compile()
