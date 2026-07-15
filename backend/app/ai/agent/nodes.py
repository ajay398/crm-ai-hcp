from langchain_core.messages import SystemMessage

from app.ai.agent.prompts import SYSTEM_PROMPT
from app.ai.llm import llm
from app.ai.tools import TOOLS

llm_with_tools = llm.bind_tools(TOOLS)


def chatbot_node(state):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"],
    ]

    response = llm_with_tools.invoke(messages)

    print("\n====================")
    print("AI RESPONSE")
    print("====================")
    print(response)
    print("====================")
    print("TOOL CALLS")
    print(response.tool_calls)
    print("====================\n")

    return {
        "messages": [response]
    }