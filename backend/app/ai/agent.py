from langchain_core.messages import HumanMessage

from app.ai.llm import llm


class CRMAgent:

    def invoke(self, message: str) -> str:
        response = llm.invoke(
            [
                HumanMessage(content=message)
            ]
        )

        return response.content


agent = CRMAgent()