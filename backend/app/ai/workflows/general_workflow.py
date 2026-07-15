from langchain_core.messages import HumanMessage

from app.ai.llm import llm


class GeneralWorkflow:

    def execute(self, message: str):

        response = llm.invoke(
            [
                HumanMessage(
                    content=message
                )
            ]
        )

        return {
            "success": True,
            "data": response.content,
        }