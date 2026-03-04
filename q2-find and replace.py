def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    # Verify if the input is in the list
    # If input is not in the list, gives an error
    if find_val not in lst: 
        print(f"Notice: Value '{find_val}' was not found in the list.")
    # If input is in the list, replace
    else: 
        for i in range(len(lst)):
            if lst[i] == find_val:
                lst[i] = replace_val
    return lst

# Because inputs are taken in as string, need to check input type and convert number back to integer as needed    
def check_input(prompt):
    user_data = input(prompt)
    # Try to convert to an integer
    try:
        return int(user_data)
    # If it's not a number, just return it as a string
    except ValueError:
        return user_data


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

# Scenario A: Numbers 
lst = [1, 2, 3, 4, 2, 2]
print(f"List 1: {lst}") # To print out what is in the list
find_val = check_input("Search for: ") # To prompt for what to remove
replace_val = check_input("Replace with: ") # To prompt for what to replace with
find_and_replace(lst, find_val, replace_val)
print(f"Scenario 1 results: {lst}") # Print out the result

# Scenario B: Strings
lst = ["apple", "banana", "apple"]
print(f"List 2: {lst}") # To print out what is in the list
find_val = check_input("Search for: ") # To prompt for what to remove
replace_val = check_input("Replace with: ") # To prompt for what to replace with
find_and_replace(lst, find_val, replace_val)
print(f"Scenario 2 results: {lst}") # Print out the result
