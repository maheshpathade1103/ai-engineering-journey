from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt):
        pass


class OpenAIProvider(LLMProvider):

    def generate(self, prompt):
        return f"OpenAI response for: {prompt}"


class LocalModelProvider(LLMProvider):

    def generate(self, prompt):
        return f"Local model response for: {prompt}"


def ask_model(provider, prompt):
    return provider.generate(prompt)


openai = OpenAIProvider()
local_model = LocalModelProvider()

print(ask_model(openai, "Explain RAG"))
print(ask_model(local_model, "Explain embeddings"))