class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        openbracket = ""

        for i in s:
            if i == "[":
                stack.append(i)
            elif i == "{":
                stack.append(i)

            elif i == "(":
                stack.append(i)

            elif i == "]":
                openbracket = "["
                if len(stack) == 0:
                    return False
                if stack.pop() != openbracket:
                    return False
                
            elif i == "}":
                openbracket = "{"
                if len(stack) == 0:
                    return False
                if stack.pop() != openbracket:
                    return False

            elif i == ")":
                openbracket = "("
                if len(stack) == 0:
                    return False
                if stack.pop() != openbracket:
                    return False
                    
            print(stack)
            

        if len(stack) == 0:
            return True
        else:
            return False
                
