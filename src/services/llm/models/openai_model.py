from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI

from ..llm_model import LLMModel


class OpenAIModel(LLMModel):
    def __init__(self, model: str = "gpt-5.1", temperature: float = 0.7, **kwargs):
        self._model = ChatOpenAI(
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
