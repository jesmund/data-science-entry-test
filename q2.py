def find_and_replace(lst, find_val, replace_val):
  
    # Check if lst is actually a list
    if not isinstance(lst, list):
        raise TypeError("lst must be a list")
    
    # Create a new list with replacements
    modified_list = []
    for item in lst:
        if item == find_val:
            modified_list.append(replace_val)
        else:
            modified_list.append(item)
    
    return modified_list


# Test cases
if __name__ == "__main__":
    # Test 1: Replace numbers
    test1 = [1, 2, 3, 4, 2, 2]
    result1 = find_and_replace(test1, 2, 5)
    print(f"Test 1 - Original: {test1}")
    print(f"Replace 2 with 5: {result1}")
    
    # Test 2: Replace strings
    test2 = ["apple", "banana", "apple"]
    result2 = find_and_replace(test2, "apple", "orange")
    print(f"\nTest 2 - Original: {test2}")
    print(f"Replace 'apple' with 'orange': {result2}")