
# ==========================================
# AI APPLICATION COST CALCULATOR
# ==========================================

"""
This application calculates estimated LLM API costs.

It demonstrates:
1. Function decomposition
2. Parameters and return values
3. Default arguments
4. Type hints
5. Input validation
6. Reusable calculations
7. Dictionary-based model configuration
"""


# 1. Model pricing configuration

MODEL_PRICING = {
    "model_a": {
        "input_per_million": 0.15,
        "output_per_million": 0.60
    },
    "model_b": {
        "input_per_million": 0.50,
        "output_per_million": 1.50
    }
}


# 2. Validate token count

def validate_tokens(tokens: int) -> None:

    if not isinstance(tokens, int) or isinstance(tokens, bool):
        raise TypeError("Token count must be an integer")

    if tokens < 0:
        raise ValueError("Token count cannot be negative")


# 3. Calculate input cost

def calculate_input_cost(
    input_tokens: int,
    price_per_million: float
) -> float:

    validate_tokens(input_tokens)

    if price_per_million < 0:
        raise ValueError("Price cannot be negative")

    return (input_tokens / 1_000_000) * price_per_million


# 4. Calculate output cost

def calculate_output_cost(
    output_tokens: int,
    price_per_million: float
) -> float:

    validate_tokens(output_tokens)

    if price_per_million < 0:
        raise ValueError("Price cannot be negative")

    return (output_tokens / 1_000_000) * price_per_million


# 5. Calculate total cost

def calculate_total_cost(
    input_tokens: int,
    output_tokens: int,
    input_price: float,
    output_price: float
) -> dict[str, float]:

    input_cost = calculate_input_cost(
        input_tokens,
        input_price
    )

    output_cost = calculate_output_cost(
        output_tokens,
        output_price
    )

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": input_cost + output_cost
    }


# 6. Get model pricing

def get_model_pricing(model_name: str) -> dict[str, float]:

    if model_name not in MODEL_PRICING:
        raise ValueError(f"Unknown model: {model_name}")

    return MODEL_PRICING[model_name]


# 7. Generate cost report

def generate_report(
    model_name: str,
    input_tokens: int,
    output_tokens: int
) -> dict:

    pricing = get_model_pricing(model_name)

    costs = calculate_total_cost(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_price=pricing["input_per_million"],
        output_price=pricing["output_per_million"]
    )

    return {
        "model": model_name,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        **costs
    }


# 8. Display report

def display_report(report: dict) -> None:

    print("\n========== AI COST REPORT ==========")

    print("Model:", report["model"])
    print("Input tokens:", report["input_tokens"])
    print("Output tokens:", report["output_tokens"])

    print(
        "Input cost: $",
        f"{report['input_cost']:.8f}",
        sep=""
    )

    print(
        "Output cost: $",
        f"{report['output_cost']:.8f}",
        sep=""
    )

    print(
        "Total cost: $",
        f"{report['total_cost']:.8f}",
        sep=""
    )


# 9. Application entry point

def main() -> None:

    try:

        print("Available models:", list(MODEL_PRICING))

        model_name = input("Enter model name: ").strip()

        input_tokens = int(
            input("Enter input token count: ")
        )

        output_tokens = int(
            input("Enter output token count: ")
        )

        report = generate_report(
            model_name,
            input_tokens,
            output_tokens
        )

        display_report(report)

    except (ValueError, TypeError) as error:

        print("Error:", error)


if __name__ == "__main__":
    main()
