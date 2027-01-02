# This file itself is a Python module.

APP_NAME = "AI Engineering Journey"

DEFAULT_MODEL = "mock-model"


def calculate_cost(
    input_tokens: int,
    output_tokens: int,
    input_rate: float,
    output_rate: float
) -> float:

    input_cost = input_tokens * input_rate / 1_000_000
    output_cost = output_tokens * output_rate / 1_000_000

    return input_cost + output_cost


def display_application_info():
    print(f"Application: {APP_NAME}")
    print(f"Default model: {DEFAULT_MODEL}")


display_application_info()

cost = calculate_cost(
    input_tokens=1000,
    output_tokens=500,
    input_rate=0.15,
    output_rate=0.60
)

print(f"Estimated cost: ${cost:.6f}")