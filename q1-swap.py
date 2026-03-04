def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    if not (isinstance(x, int) and isinstance(y, int)): # To check whether inputs meet the requirement
        return -1 # Return error if requirement not met
    else:
        # Function to swap
        x, y = y, x
        print(f"Output: x = {x}, y = {y}") # To return the output
    return

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

print("Scenario 1: x = 'Apple', y = 10") # Setting input values
result1 = swap("Apple", 10)
if result1 == -1:
    print("Error: Inputs must be numeric.")

print("\nScenario 2: x = 9, y = 17") # Setting input values
swap(9, 17)

# try:
#     x = int(input("please input a numeric whole value of X: ")) # To accept input X from user
#     y = int(input("Please input a numeric whole value of Y: ")) # To accept input Y from user
#     print(f"Input: x = {x}, y = {y}")
#     swap(x,y)
# except ValueError:
#     print("Please input only numeric whole numbers.")