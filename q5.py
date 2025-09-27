def check_divisibility(num, divisor):
     
    # Check if both inputs are numeric
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        return False
    
    # Check for division by zero
    if divisor == 0:
        return False
    
    # Check divisibility using modulo operator
    return num % divisor == 0

# Task 2: Invoke the function with the specified scenarios

# Scenario 1: 10, 2
result1 = check_divisibility(10, 2)
print(f"check_divisibility(10, 2) = {result1}")

# Scenario 2: 7, 3
result2 = check_divisibility(7, 3)
print(f"check_divisibility(7, 3) = {result2}")

# Additional test cases to demonstrate the function
print("\nAdditional test cases:")
print(f"check_divisibility(15, 5) = {check_divisibility(15, 5)}")
print(f"check_divisibility(8, 3) = {check_divisibility(8, 3)}")
print(f"check_divisibility(0, 5) = {check_divisibility(0, 5)}")
print(f"check_divisibility(5, 0) = {check_divisibility(5, 0)}")  # Division by zero case