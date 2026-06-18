# parameters.py - Understanding Function Parameters in Python
# Different ways to pass arguments to functions

print("=== Function Parameters ===\n")

# 1. Positional arguments (order matters)
print("1. Positional arguments:")
def describe_pet(name, animal_type):
    print(f"   {name} is a {animal_type}")

describe_pet("Max", "dog")     # Correct order
describe_pet("cat", "Whiskers")  # Wrong order - be careful!

# 2. Keyword arguments
print("\n2. Keyword arguments:")
def student_info(name, course, year):
    print(f"   {name} - {course}, Year {year}")

student_info(name="John", course="Computer Science", year=2)
student_info(year=1, name="Jane", course="Mathematics")  # Order doesn't matter

# 3. Default parameters
print("\n3. Default parameters:")
def order_coffee(size="medium", coffee_type="latte", extras=""):
    order = f"   {size} {coffee_type}"
    if extras:
        order += f" with {extras}"
    print(order)

order_coffee()                          # All defaults
order_coffee("large")                   # Custom size
order_coffee("small", "espresso")       # Custom size and type
order_coffee(extras="vanilla syrup")    # Custom extras only

# 4. Variable number of arguments (*args)
print("\n4. Variable arguments (*args):")
def calculate_sum(*numbers):
    """Sum any number of arguments"""
    total = sum(numbers)
    count = len(numbers)
    return total, count

total, count = calculate_sum(1, 2, 3, 4, 5)
print(f"   Sum of {count} numbers = {total}")

total, count = calculate_sum(10, 20, 30)
print(f"   Sum of {count} numbers = {total}")

# 5. Variable keyword arguments (**kwargs)
print("\n5. Variable keyword arguments (**kwargs):")
def print_user_info(**info):
    """Print any user information"""
    for key, value in info.items():
        print(f"   {key}: {value}")

print_user_info(name="Alice", age=25, city="Berlin")
print()
print_user_info(name="Bob", job="Engineer", salary=75000, experience="5 years")

# 6. *args and **kwargs together
print("\n6. *args and **kwargs together:")
def make_sandwich(size, *fillings, **extras):
    print(f"   Making a {size} sandwich with:")
    for filling in fillings:
        print(f"     - {filling}")
    if extras:
        print("   Extras:")
        for key, value in extras.items():
            print(f"     {key}: {value}")

make_sandwich("large", "ham", "cheese", "lettuce", toast=True, no_onions=True)

# 7. Positional-only parameters (Python 3.8+)
print("\n7. Positional-only parameters (before /):")
def divide(a, b, /):
    """a and b must be positional"""
    return a / b

print(f"   divide(10, 3) = {divide(10, 3):.2f}")
# divide(a=10, b=3)  # This would cause an error!

# 8. Keyword-only parameters (after *)
print("\n8. Keyword-only parameters (after *):")
def create_account(name, *, password, confirm_password):
    """name is positional, rest are keyword-only"""
    if password == confirm_password:
        print(f"   Account created for {name}")
    else:
        print("   Passwords don't match!")

create_account("Alice", password="pass123", confirm_password="pass123")
# create_account("Bob", "password123", "password123")  # This would cause error!

print("\n=== End of Parameters Tutorial ===")