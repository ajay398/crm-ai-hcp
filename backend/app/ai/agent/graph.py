from langgraph.graph import StateGraph
from langgraph.graph import START
from langgraph.graph import END

from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

from app.ai.agent.nodes import chatbot_node
from app.ai.agent.state import CRMState
from app.ai.tools import TOOLS

builder = StateGraph(CRMState)

builder.add_node(
    "chatbot",
    chatbot_node,
)

builder.add_node(
    "tools",
    ToolNode(TOOLS),
)

builder.add_edge(
    START,
    "chatbot",
)

builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

builder.add_edge(
    "tools",
    "chatbot",
)



crm_graph = builder.compile()