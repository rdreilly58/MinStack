from min_stack import MinStack

def main():
    """Example usage of MinStack."""
    min_stack = MinStack()
    
    # Push some values
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    
    print(f"Current minimum: {min_stack.get_min()}")  # Returns -3
    
    min_stack.pop()
    print(f"Top element: {min_stack.top()}")          # Returns 0
    print(f"Current minimum: {min_stack.get_min()}")  # Returns -2

if __name__ == "__main__":
    main()