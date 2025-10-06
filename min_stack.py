class MinStack:
    """
    A stack that supports push, pop, top, and retrieving the minimum element in constant time.
    """
    
    def __init__(self):
        """Initialize the MinStack."""
        self.stack = []
        self.min_stack = []
    
    def push(self, val: int) -> None:
        """Push element val onto stack."""
        self.stack.append(val)
        
        # If min_stack is empty or val is <= current minimum, push to min_stack
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self) -> None:
        """Remove the element on the top of the stack."""
        if not self.stack:
            return
        
        val = self.stack.pop()
        
        # If the popped value is the current minimum, pop from min_stack too
        if self.min_stack and val == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self) -> int:
        """Get the top element."""
        if not self.stack:
            raise IndexError("Stack is empty")
        return self.stack[-1]
    
    def get_min(self) -> int:
        """Retrieve the minimum element in the stack."""
        if not self.min_stack:
            raise IndexError("Stack is empty")
        return self.min_stack[-1]