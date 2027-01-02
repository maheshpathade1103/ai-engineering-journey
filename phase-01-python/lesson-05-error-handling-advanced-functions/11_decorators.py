from functools import wraps


def log_execution(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        print(f"Executing: {function.__name__}")

        result = function(*args, **kwargs)

        print(f"Completed: {function.__name__}")

        return result

    return wrapper


@log_execution
def calculate_total(first, second):
    return first + second


@log_execution
def generate_response(prompt, model="model-a"):
    return f"Response generated using {model}: {prompt}"


print(calculate_total(10, 20))

print(
    generate_response(
        "Explain RAG",
        model="model-b"
    )
)