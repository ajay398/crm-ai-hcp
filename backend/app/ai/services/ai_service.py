from json import loads

from langchain_core.messages import HumanMessage, ToolMessage
from sqlalchemy.orm import Session

from app.ai.agent.graph import crm_graph


class AIService:

    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def chat(
        self,
        message: str,
    ):

        result = crm_graph.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=message
                    )
                ]
            }
        )

        messages = result["messages"]

        # Find the latest tool output
        for msg in reversed(messages):

            if isinstance(msg, ToolMessage):

                try:
                    return loads(msg.content)

                except Exception:

                    return {
                        "success": False,
                        "message": msg.content,
                    }

        # Fallback to assistant text
        last = messages[-1]

        return {
            "tool": None,
            "success": True,
            "message": "Assistant response",
            "data": last.content,
        }