from langchain_core.messages import HumanMessage
from langchain_core.messages import SystemMessage

from app.ai.llm import llm
from app.ai.orchestrator.intent import AIIntent
from app.ai.prompts.intent_prompt import INTENT_PROMPT


class AIOrchestrator:

    def classify(
        self,
        message: str,
    ) -> AIIntent:

        response = llm.invoke(
            [
                SystemMessage(
                    content=INTENT_PROMPT
                ),
                HumanMessage(
                    content=message
                ),
            ]
        )

        intent = response.content.strip()

        try:
            return AIIntent(intent)

        except ValueError:
            return AIIntent.GENERAL_CHAT