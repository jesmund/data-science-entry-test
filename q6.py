def find_first_negative(lst):
    """
    Initialize counter: i = 0 starts at the first index
    While loop condition: while i < len(lst) continues as long as we haven't reached the end of the list
    Check for negative: if lst[i] < 0 tests if the current element is negative
    Return if found: return lst[i] immediately returns the first negative number found
    Increment counter: i += 1 moves to the next element
    Default return: return "No negatives" executes only if no negative numbers were found
   
    """
    i = 0
    while i < len(lst):
        if lst[i] < 0:
            return lst[i]
        i += 1
    return "No negatives"

# Task 2
# Invoke the function "find_first_negative" using the following scenarios:

# Test case 1: List with negative numbers
result1 = find_first_negative([3, 5, -1, 7, -2, 8])
print(f"Result for [3, 5, -1, 7, -2, 8]: {result1}")

# Test case 2: List without negative numbers
result2 = find_first_negative([2, 10, 7, 0])
print(f"Result for [2, 10, 7, 0]: {result2}")