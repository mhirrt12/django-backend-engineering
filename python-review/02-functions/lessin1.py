#1,How do we create a function?
   # Python uses the def keyword to define a function.
def say_hello():
    print("Hello, welcome to Python!")
   #To execute it, we must call it:
say_hello()
   #OutPut
   #Hello, welcome to Python!

# 2.Parameters vs Arguments
     # Parameter: A variable declared in the function definition.

     # Argument: The actual value passed when calling the function.
def greet(name):
    print(f"Hello {name}")

greet("Kalkidan")

# - name is a parameter.
# - "Kalkidan" is an argument.

# 3. Different types of function arguments
# A. Positional arguments
    # Values are assigned according to their positions.
def student_info(name, age):
    print(name)
    print(age)

student_info("Kalkidan", 21)

# Output:
#     Kalkidan
#      21
# What happens if we reverse the arguments?
student_info(21, "Kalkidan")
# Python assigns values according to position, not their meaning.

#B. Keyword arguments
#Instead of depending on position, we specify parameter names.
def student_info(name, age):
    print(name)
    print(age)

student_info(age=21, name="Kalkidan")
#Even though we changed the order, the result is correct.
# C. Default arguments
# A parameter can have a default value.
def greet(name, message="Welcome"):
    print(f"{message}, {name}")

greet("Kalkidan")
greet("Kalkidan", "Good morning")


# Output:Welcome, Kalkidan
# Good morning, Kalkidan
# If you don't provide message, Python uses "Welcome".

#D. *args
#Sometimes we don't know how many positional arguments will be provided.
def calculate_total(*numbers):
    total = sum(numbers)
    print(total)

calculate_total(10, 20)
calculate_total(10, 20, 30, 40)
# Inside the function, numbers is a tuple.
      # Output:
      # 30
      # 100
      
#E. **kwargs
# What if we want to accept multiple keyword arguments?
def display_user(**details):
    print(details)

display_user(
    name="Kalkidan",
    age=21,
    department="Software Engineering"
)
#output:
# {
#     'name': 'Kalkidan',
#     'age': 21,
#     'department': 'Software Engineering'
# }
#Inside the function, details is a dictionary.

#4. A function can return multiple values
def calculate(a, b):
    total = a + b
    difference = a - b

    return total, difference


result = calculate(20, 10)

print(result)
#OutPut(30, 10)
# Python actually returns a tuple.
# You can unpack it:
total, difference = calculate(20, 10)
print(total)
print(difference)
# Output:
# 30
# 10