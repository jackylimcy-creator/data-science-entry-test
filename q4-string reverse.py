def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """

    # Candid check: ensures the input is actually a string
    if not isinstance(s, str):
        return "Input must be a string."
    
    # Task 1 Implementation: Using Python's slicing trick
    return s[::-1]



# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

input_1 = "Hello World" #Scenario 1 input
#input_1 = input("Please input a string: ") # Input for string 1
print(f"Scenario 1: {input_1}") # Display what is the input
print(f"Reverse output: {string_reverse(input_1)}") # Display what is the output

input_2 = "Python" #Scenario 2 input
#input_2 = input("Please input a string: ") # Input for string 2
print(f"Scenario 2: {input_2}") # Display what is the input
print(f"Reverse output: {string_reverse(input_2)}") # Display what is the output
