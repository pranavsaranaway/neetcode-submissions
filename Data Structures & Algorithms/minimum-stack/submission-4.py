class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = [float("inf")]
       
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minStack[-1] >= val:
            self.minStack.append(val)
        


    def pop(self) -> None:
        popped = self.stack.pop()
        if popped == self.minStack[-1]:
            self.minStack.pop()

        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        
