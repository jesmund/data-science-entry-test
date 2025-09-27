def swap(x, y):
    # Check if both x and y are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1
    
    # Swap values using arithmetic operations (only using x and y)
    x = x + y
    y = x - y
    x = x - y
  
    return x, y

# Test cases
print("Test 1: One non-numeric")
result = swap("Apple", 10)
print(f"Returned: {result}")
print()

print("Test 2: Both numeric")
result = swap(9, 17)
print(f"Returned: {result}")
print()