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

# Exercise 3 – Intermediate
# Create a function called create_user.

# Requirements:
# - Accept name and email.
# - Accept age with a default value of 18.
# - Return a dictionary containing all three values.
# Example:
#     create_user(
#     name="Abebe",
#     email="abebe@gmail.com"
# )
#     Expected result:
#         {
#     "name": "Abebe",
#     "email": "abebe@gmail.com",
#     "age": 18
# }
def create_user(username, email, age=18):
    user = {
        "username": username,
        "email": email,
        "age": age
    }
    return user 
crate_user_result = create_user("kalkidan", "kale@gmail.com")
print(crate_user_result)


def calculate_order(name,*price ,**information):
    total_price=sum(price)
    user_info={
        "userName":name,
        "TotalPrice":total_price,
        "additionalInformation":information
    }
    return user_info
    
print(calculate_order(
    "Kalkidan",
    100,
    200,
    50,
    city="Debre Berhan",
    payment="Cash"
))