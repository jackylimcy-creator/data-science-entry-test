def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # Check if the key exists before updating
    if key in dct:
        print(f"Original value for '{key}': {dct[key]}")
    
    # Update the dictionary
    dct[key] = value
    print(f"New value for '{key}': {dct[key]}")
    
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

# Scenario 1: Empty dictionary
dct = {} # Resetting the dictionary
print("Scenario 1:")

if not dct: # To check whether is dictionary empty, and print out corresponding results accordingly
    print("The dictionary is empty.")
else:
    print(dct) # If dictionary is not empty, print out what's inside it

print("--- Dictionary Manager (Type 'exit' as the key to stop) ---")

while True:
    key = input("Please input a new or existing Key: ") # Input for Key
    if key.lower() == 'exit': # Checking, if input is "Exit", end the program
        print("Closing program. Final dictionary state:", dct)
        break
    else:
        value = input("Please input a value for the Key: ") # Input for the value of the Key
        result1 = update_dictionary(dct, key, value)
        print(f"Updated Dictionary: {result1}") # To print out the result


# Scenario 2: Existing key
print("Scenario 2:")

if not dct: # To check whether is dictionary empty, and print out corresponding results accordingly
    print("The dictionary is empty.")
else:
    print(dct) # If dictionary is not empty, print out what's inside it

print("--- Dictionary Manager (Type 'exit' as the key to stop) ---")

while True:
    key = input("Please input a new or existing Key: ") # Input for Key
    if key.lower() == 'exit': # Checking, if input is "Exit", end the program
        print("Closing program. Final dictionary state:", dct)
        break
    else:
        value = input("Please input a Value for the Key: ") # Input for the value of the Key
        result2 = update_dictionary(dct, key, value)
        print(f"Updated Dictionary: {result2}") #To print out the result
