# Exercise 1 – Basic
# Create a function called calculate_square.

# Requirements:
# - Accept one parameter called number.
# - Calculate its square.
# - Return the result.
# - Call it with 5.
# Expected output:
# 25
def calculate_square(number):
    return number ** 2

result = calculate_square(5)
print(result)

# Exercise 2 – Intermediate
# Create a function called calculate_average.

# Requirements:
# - Accept any number of positional arguments using *args.
# - Calculate the average.
# - Return the result.
# Example:
# calculate_average(80, 90, 70)
# expected output:80.0

def calculate_average(*args):
    if(len(args) == 0):
        return 0
    return sum(args) / len(args)    
calculate_average_result = calculate_average(80, 90, 70)
print(calculate_average_result)