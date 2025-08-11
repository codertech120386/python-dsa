class MinStack:
    def __init__(self):
        self.normal_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.normal_stack.append(val)
        value = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(value)

    def pop(self) -> None:
        self.normal_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.normal_stack[-1]

    def get_min(self) -> int:
        return self.min_stack[-1]


minStack = MinStack()
minStack.push(-2)
minStack.push(0)
minStack.push(-3)
print(minStack.get_min())
minStack.pop()
print(minStack.top())
print(minStack.get_min())
