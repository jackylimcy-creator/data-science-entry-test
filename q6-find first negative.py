def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    i = 0
    #negatives = []
    
    while i < len(lst):
        if lst[i] < 0:
            # Task 1: Return the first negative number immediately
            return lst[i] 
        i += 1 
        
    # If the loop finishes without returning, no negatives exist
    return "No negatives found"

    # Keep going until we've checked every single index
    # while i < len(lst):
    #     if lst[i] < 0:
    #         negatives.append(lst[i]) # Add it to our collection
    #     i += 1 # Move to the next index
        
    # # Check if we actually found anything
    # if len(negatives) > 0:
    #     return negatives
    # else:
    #     return "No negatives found"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

list_a = [3, 5, -1, 7, -2, 8]
list_b = [2, 10, 7, 0]

print(f"List A: {list_a}") # To print out the list
print(f"Result for list A: {find_first_negative(list_a)}") # Output
print(f"List B: {list_b}") # To print out the list
print(f"Result for list B: {find_first_negative(list_b)}") # Output