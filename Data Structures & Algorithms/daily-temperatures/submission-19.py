class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        length  = len(temperatures)
        res = [0]*length
        stack = [] # pair: [temp, index]

        for i,t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stemp, sindex = stack.pop()
                res[sindex] =  i - sindex

            stack.append((t,i))

        return res



        
            
