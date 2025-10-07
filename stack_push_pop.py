def push(n):
    stack = []
    for i in range(n+1):
        stack.append(i)
        print(f"Pushed {i}, Stack: {stack}")
    return stack

def pop(stack):
    if len(stack) == 0:
        return None  # or raise an exception
    return stack.pop()
    # for _ in range(5):
    #     popped_value = pop(stack)
    #     print(f"Popped {popped_value}, Stack: {stack}")
    # return stack    

# Example usage
if __name__ == "__main__":
    n=input("Enter the number of elements to push onto the stack: ")
    n=int(n)
    stack = push(n)
    for _ in range(n):
        popped_value = pop(stack)
        print(f"Popped {popped_value}, Stack: {stack}")