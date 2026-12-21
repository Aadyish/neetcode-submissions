class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        speedpos = [] # index,value
        time = []
        stack = []
        fleet = 0

        for i in range(len(position)):
            speedpos.append((position[i],speed[i]))

        sortpos = sorted(speedpos, key=lambda x: x[0], reverse = True)

        print(sortpos)

        for j in sortpos:
            distance = target - j[0]
            t = distance / j[1]
            time.append(t)

        for k in time:
            if len(stack) == 0:
                stack.append(k)
                continue
            if stack[-1] < k:
                stack.append(k)
        
        return len(stack)
            



  
        
        


    
            
            