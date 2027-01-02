import time
from functools import wraps


def retry(
    max_attempts: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0
):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            delay = initial_delay

            for attempt in range(1, max_attempts + 1):

                try:
                    return function(*args, **kwargs)

                except TimeoutError:

                    if attempt == max_attempts:
                        raise

                    print(
                        f"Attempt {attempt} failed. "
                        f"Retrying in {delay:.1f} seconds."
                    )

                    time.sleep(delay)

                    delay *= backoff_factor

        return wrapper

    return decorator


attempt_count = 0


@retry(
    max_attempts=3,
    initial_delay=1,
    backoff_factor=2
)
def call_llm():

    global attempt_count

    attempt_count += 1

    print("Calling LLM API...")

    if attempt_count < 3:
        raise TimeoutError("LLM request timed out")

    return "LLM response generated successfully"


try:
    response = call_llm()
    print(response)

except TimeoutError as error:
    print("Request failed:", error)