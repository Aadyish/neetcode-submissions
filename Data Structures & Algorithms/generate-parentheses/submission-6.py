class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        prevstack = ["("]
        newstack = []

    
        while len(prevstack[0]) != 2*n:
            while len(prevstack) > 0:

                current = prevstack.pop()

                newopenstr = current + "(" 
                newclosestr = current + ")"

                if self.check(newopenstr,n) == True:
                    newstack.append(newopenstr)
                
                if self.check(newclosestr,n) == True:
                    newstack.append(newclosestr)
            
            prevstack = newstack
            newstack = []
        
        return prevstack


                
                
    def check(self, string,n):
        opn, close = 0,0
        for i in string:
            if i == "(":
                opn += 1
            else:
                close += 1
        
        if len(string) == 2*n and opn != close:
            return False
        
        if close > opn:
            return False

        return True 
                

        

        
            
