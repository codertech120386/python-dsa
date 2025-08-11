class MinStack:
    def __init__(self):
        self.p_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.p_stack.append(val)
        self.calculate_min("push", val)
        return None

    def pop(self) -> None:
        popped = self.p_stack.pop()
        self.calculate_min("pop", popped)
        return None

    def top(self) -> int:
        return self.p_stack[-1]

    def getMin(self) -> int:
        if len(self.min_stack) > 0:
            return self.min_stack[-1]
        return 0

    def calculate_min(self, operation: str, val: int = None):
        if operation == "push":
            if len(self.min_stack) == 0:
                self.min_stack.append(val)
            elif val <= self.min_stack[-1]:
                self.min_stack.append(val)
        elif operation == "pop":
            if len(self.min_stack) > 0 and val == self.min_stack[-1]:
                self.min_stack.pop()
            elif len(self.min_stack) > 0 and self.p_stack[-1] < self.min_stack[-1]:
                self.min_stack.append(self.p_stack[-1])


# Your MinStack object will be instantiated and called as such:
obj = MinStack()
print(obj.push(2))
print(obj.push(0))
print(obj.push(3))
print(obj.push(0))
print(obj.min_stack)
print(obj.p_stack)
print(obj.getMin())
print(obj.pop())
print(obj.getMin())
print(obj.pop())
print(obj.getMin())
print(obj.pop())
print(obj.getMin())
