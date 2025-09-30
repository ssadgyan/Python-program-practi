def push():
    stack = []
    for i in range(5):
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
    stack = push()
    for _ in range(5):
        popped_value = pop(stack)
        print(f"Popped {popped_value}, Stack: {stack}")