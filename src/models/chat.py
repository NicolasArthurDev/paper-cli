from enum import Enum


class Chat():
    """Representa um chat com mensagens."""

    queries: list[str]
    responses: list[str]

    def __init__(self, messages: list[str] = []):
        self.messages = messages