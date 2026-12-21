class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        length = len(tokens) - 1
        stack = []
        print(stack)
        res = 0 

        for i in tokens:
            if (i=="+" or i == "-" or i == "/" or i == "*"):
                num1 = stack.pop()
                num2 = stack.pop()
                res = self.calc(num1,num2,i)
                stack.append(res)
                continue

            stack.append(i)
            print(stack)
        
        return int(stack.pop())
        
       


    
    def calc(self,a,b,c): # number, number, operator
        a = int(a)
        b = int(b)
        result = 0
        if c == "+":
            result = b + a
        if c == "-":
            result = b - a
        if c == "*":
            result = b * a
        if c == "/":
            result = b / a
        
        return result


        