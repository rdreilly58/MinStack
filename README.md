# MinStack

A Python implementation of a stack data structure that supports retrieving the minimum element in constant time O(1).

## Features

- `push(val)`: Push element val onto stack
- `pop()`: Remove the element on the top of the stack
- `top()`: Get the top element
- `get_min()`: Retrieve the minimum element in the stack

All operations run in O(1) time complexity.

## Usage

```python
from min_stack import MinStack

# Create a new MinStack
stack = MinStack()

# Push elements
stack.push(-2)
stack.push(0)
stack.push(-3)

# Get minimum element
print(stack.get_min())  # -3

# Pop and check top
stack.pop()
print(stack.top())      # 0
print(stack.get_min())  # -2
```

## Running the Example

```bash
cd MinStack
python example.py
```