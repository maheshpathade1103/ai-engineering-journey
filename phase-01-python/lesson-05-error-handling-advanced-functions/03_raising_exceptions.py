def calculate_llm_cost(
    input_tokens: int,
    output_tokens: int,
    input_rate: float,
    output_rate: float
) -> float:

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative")

    if input_rate < 0 or output_rate < 0:
        raise ValueError("Pricing rates cannot be negative")

    input_cost = input_tokens * input_rate / 1_000_000
    output_cost = output_tokens * output_rate / 1_000_000

    return input_cost + output_cost


try:
    cost = calculate_llm_cost(
        input_tokens=1000,
        output_tokens=500,
        input_rate=0.15,
        output_rate=0.60
    )

    print(f"Total cost: ${cost:.6f}")

except ValueError as error:
    print("Validation error:", error)