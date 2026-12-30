from abc import ABC, abstractmethod


# Abstraction
class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass


# Concrete implementation
class MockLLMProvider(LLMProvider):

    def generate(self, prompt: str) -> str:
        return f"Generated response for: {prompt}"


# Single responsibility: only handles summarization
class DocumentSummarizer:

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def summarize(self, content: str) -> str:
        if not content.strip():
            raise ValueError("Document content cannot be empty")

        prompt = f"Summarize this document:\n{content}"

        return self.provider.generate(prompt)


provider = MockLLMProvider()

summarizer = DocumentSummarizer(provider)

document = """
Python is widely used in artificial intelligence.
It supports machine learning, data processing,
automation, and LLM application development.
"""

summary = summarizer.summarize(document)

print(summary)