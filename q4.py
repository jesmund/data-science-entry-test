def string_reverse(s):
# The string_reverse function takes one parameter s (expected to be a string) and returns it reversed using slice notation [::-1]    
    
    return s[::-1]


# Task 2
# Invoke the function "string_reverse" using the following scenarios:

# Test with "Hello World"
result1 = string_reverse("Hello World")
print(f"Original: 'Hello World' -> Reversed: '{result1}'")

# Test with "Python"
result2 = string_reverse("Python")
print(f"Original: 'Python' -> Reversed: '{result2}'")

# Additional test to show it works
result3 = string_reverse("12345")
print(f"Original: '12345' -> Reversed: '{result3}'")