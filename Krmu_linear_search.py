#linear search
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

numbers = list(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter the number to search for: "))

result = linear_search(numbers, target)

if result != -1:
    print(f"Found {target} at index {result}")
else:
    print(f"{target} not found in the list")
