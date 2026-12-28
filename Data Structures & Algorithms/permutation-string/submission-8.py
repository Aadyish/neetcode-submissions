class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        target = {}
        solution = {}

        if len(s1) > len(s2):
            return False 

        for i in range(len(s1)): 
            target[s1[i]] = target.get(s1[i], 0) + 1  
            solution[s2[i]] = solution.get(s2[i], 0) + 1  
        
        l = 0 

        for r in range(len(s1), len(s2)):

            if target == solution:
                return True 

            solution[s2[r]] = solution.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                solution[s2[l]] -= 1

                if solution[s2[l]] == 0:
                    del solution[s2[l]]
                l += 1

        return target == solution
        
