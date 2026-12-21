class MinStack:

    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        print(self.stack)
        

    def pop(self) -> None:
        val = self.stack.pop(-1)
        #self.stack.remove(val)
        print(self.stack)
        return val
        

    def top(self) -> int:
        val = self.stack[-1]
        return val

    def getMin(self) -> int:
        return min(self.stack)
        
