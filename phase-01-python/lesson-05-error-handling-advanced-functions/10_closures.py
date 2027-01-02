def create_cost_calculator(rate_per_million: float):

    def calculate_cost(tokens: int) -> float:

        if tokens < 0:
            raise ValueError("Tokens cannot be negative")

        return tokens * rate_per_million / 1_000_000

    return calculate_cost


input_cost_calculator = create_cost_calculator(0.15)
output_cost_calculator = create_cost_calculator(0.60)

print(input_cost_calculator(1000))
print(output_cost_calculator(1000))