class Stack:
    def __init__(self) -> None:
        self.stack: list[int] = []

    def __len__(self) -> int:
        return len(self.stack)

    def __bool__(self) -> bool:
        return len(self.stack) != 0

    def push(self, value: int) -> None:
        self.stack.append(value)

    def pop(self) -> int:
        return self.stack.pop()

    def peek(self) -> int:
        return self.stack[-1]
