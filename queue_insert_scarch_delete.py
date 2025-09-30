def insert(arr, index, value):
    """Insert value at specified index in the array."""
    if index < 0 or index > len(arr):
        raise IndexError("Index out of bounds")
    return arr[:index] + [value] + arr[index:]

def delete(arr, index):
    """Delete element at specified index from the array."""
    if index < 0 or index >= len(arr):
        raise IndexError("Index out of bounds")
    return arr[:index] + arr[index + 1:]

def scarch(arr, target):
    """Search for target in the array and return its index, or -1 if not found."""
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1

# Example usage
if __name__ == "__main__":
    sample_array = [10, 20, 30, 40, 50]
    target_value = 30
    result = scarch(sample_array, target_value)
    if result != -1:
        print(f"Element found at index: {result}")
    else:
        print("Element not found in the array.")

    # Insert example
    index_to_insert = 2
    value_to_insert = 25
    new_array = insert(sample_array, index_to_insert, value_to_insert)
    print(f"Array after insertion: {new_array}")
    
    # Delete example
    index_to_delete = 3
    new_array = delete(new_array, index_to_delete)
    print(f"Array after deletion: {new_array}")