import random
import time


class LLMError(Exception):
    """Base LLM application exception."""


class LLMTimeoutError(LLMError):
    """Raised when the LLM request times out."""


class LLMRateLimitError(LLMError):
    """Raised when the provider rate limit is exceeded."""


class LLMUnavailableError(LLMError):
    """Raised when the provider is unavailable."""


class MockLLMClient:

    def __init__(self, model: str):
        self.model = model

    def generate(self, prompt: str) -> str:

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        outcome = random.choice(
            ["success", "timeout", "rate_limit", "unavailable"]
        )

        if outcome == "timeout":
            raise LLMTimeoutError("Request timed out")

        if outcome == "rate_limit":
            raise LLMRateLimitError("Rate limit exceeded")

        if outcome == "unavailable":
            raise LLMUnavailableError("Provider unavailable")

        return f"Response from {self.model}: {prompt}"


class LLMService:

    def __init__(
        self,
        client: MockLLMClient,
        max_attempts: int = 3
    ):
        self.client = client
        self.max_attempts = max_attempts

    def generate_response(self, prompt: str) -> str:

        delay = 1.0

        for attempt in range(1, self.max_attempts + 1):

            try:
                return self.client.generate(prompt)

            except (
                LLMTimeoutError,
                LLMRateLimitError,
                LLMUnavailableError
            ) as error:

                if attempt == self.max_attempts:
                    raise LLMError(
                        "LLM request failed after maximum attempts"
                    ) from error

                print(
                    f"Attempt {attempt} failed: {error}"
                )

                print(f"Retrying in {delay:.1f} seconds")

                time.sleep(delay)

                delay = min(delay * 2, 8)

        raise LLMError("Unexpected request failure")


def main():

    client = MockLLMClient(model="mock-model")

    service = LLMService(
        client=client,
        max_attempts=3
    )

    try:

        response = service.generate_response(
            "Explain retrieval augmented generation"
        )

        print("LLM Response:", response)

    except LLMError as error:

        print("Application error:", error)

        if error.__cause__:
            print("Original cause:", error.__cause__)

    except ValueError as error:

        print("Invalid request:", error)


if __name__ == "__main__":
    main()