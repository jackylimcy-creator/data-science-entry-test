def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # Check if both inputs are numeric (int or float)
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return "Both inputs must be numeric."
    
    # Avoid division by zero
    if divisor == 0:
        return "Divisor cannot be zero."

    # Return True if remainder is 0, else False
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

print(f"Is 10 divisible by 2? {check_divisibility(10, 2)}") # Expected: True
print(f"Is 7 divisible by 3? {check_divisibility(7, 3)}")   # Expected: False

# try:
#     num = int(input("Please key in a number: "))
#     divisor = int(input("Please key in a divisor: "))
#     print(f"Is {num} divisible by {divisor}? {check_divisibility(num, divisor)}")
# except ValueError:
#     print("Both inputs must be numeric.")
