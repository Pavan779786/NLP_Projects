# Token cost calculator with user input

input_tokens = int(input("Enter input tokens: "))
output_tokens = int(input("Enter output tokens: "))


 # not a fixed cost it is , it may change for different models
 
cost_per_1000_tokens = 0.002  

total_tokens = input_tokens + output_tokens

total_cost = (total_tokens / 1000) * cost_per_1000_tokens

print("\nTotal Tokens:", total_tokens)
print("Estimated Cost ($):", round(total_cost, 6))
