# =====================================================
# Mini Project 1: AI Application Cost Estimator
# =====================================================

# Problem Statement:
# Imagine you are building an application using an LLM API.
# You need to estimate the cost of processing a user's request.
#
# Given Information:
# 1. Input Tokens: 1,500
# 2. Output Tokens: 500
# 3. Input Token Cost: $0.15 per million tokens
# 4. Output Token Cost: $0.60 per million tokens
#
# Requirements:
# 1. Calculate the cost of input tokens.
# 2. Calculate the cost of output tokens.
# 3. Calculate the total API request cost.
# 4. Display the input cost, output cost, and total cost.
#
# Formula:
# Token Cost = (Number of Tokens / 1,000,000) * Cost per Million Tokens
#
# Total Cost = Input Cost + Output Cost
#
# Expected Output:
# Input Cost:  $0.000225
# Output Cost: $0.000300
# Total Cost:  $0.000525
#
# =====================================================
application_name = "Document AI Assistant"

input_tokens = int(input("Enter input tokens: "))
output_tokens = int(input("Enter output tokens: "))

input_cost_per_million = 0.15
output_cost_per_million = 0.60

input_cost = (input_tokens / 1_000_000) * input_cost_per_million

output_cost = (output_tokens / 1_000_000) * output_cost_per_million

total_cost = input_cost + output_cost

print("\n------ COST ESTIMATION ------")

print(f"Application: {application_name}")
print(f"Input Tokens: {input_tokens}")
print(f"Output Tokens: {output_tokens}")
print(f"Input Cost: ${input_cost:.6f}")
print(f"Output Cost: ${output_cost:.6f}")
print(f"Total Cost: ${total_cost:.6f}")