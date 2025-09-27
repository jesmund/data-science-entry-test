def update_dictionary(dct, key, value):
 
    # Check if the key already exists in the dictionary
    if key in dct:
        print(f"Original value for '{key}': {dct[key]}")
    
    # Update the dictionary with the new key-value pair
    dct[key] = value
    
    # Return the updated dictionary
    return dct

# Test scenarios
print("Scenario 1: Empty dictionary")
result1 = update_dictionary({}, "name", "Alice")
print(f"Updated dictionary: {result1}")
print()

print("Scenario 2: Key already exists")
result2 = update_dictionary({"age": 25}, "age", 26)
print(f"Updated dictionary: {result2}")
print()

