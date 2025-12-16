from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from ..llm_model import LLMModel


class GeminiModel(LLMModel):
    def __init__(
        self,
        model: str = "gemini-2.5-flash-lite",
        temperature: float = 0.7,
        **kwargs
    ):
        self._model = ChatGoogleGenerativeAI(
            model=model,
            temperature=temperature,
            **kwargs
        )

    def get_model(self) -> BaseChatModel:
        return self._model

    def invoke(self, message: str | list[BaseMessage]) -> AIMessage:
        if isinstance(message, str):
            messages = [HumanMessage(content=message)]
        else:
            messages = message

        return self._model.invoke(messages)

    async def ainvoke(self, message: str | list[BaseMessage]) -> AIMessage:
        if isinstance(message, str):
            messages = [HumanMessage(content=message)]
        else:
            messages = message

        return await self._model.ainvoke(messages)
