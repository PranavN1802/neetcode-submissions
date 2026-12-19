class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack:
            val_to_comp = self.minstack[-1]
            if val > val_to_comp:
                self.minstack.append(val_to_comp)
            else:
                self.minstack.append(val)
        else:
            self.minstack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
