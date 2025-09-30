def linear_search(arr, target):
    """
    Perform a linear search for the target in the given array.

    Parameters:
    arr (list): The list to search through.
    target: The value to search for.

    Returns:
    int: The index of the target if found, otherwise -1.
    """
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1

# Example usage
if __name__ == "__main__":
    sample_array = [10, 23, 45, 70, 11, 15]
    target_value = 70
    result = linear_search(sample_array, target_value)
    if result != -1:
        print(f"Element found at index: {result}")
    else:
        print("Element not found in the array.")