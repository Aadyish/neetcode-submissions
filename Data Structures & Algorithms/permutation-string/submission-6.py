class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length = len(s1)
        solution = {}
        freqmap = {} #letter, frequency

        l = 0

        for i in s1:
            solution[i] = 1 + solution.get(i,0)

        for r in range(len(s2)):
            freqmap[s2[r]] = 1 + freqmap.get(s2[r],0)
            
            if (r + 1- l) > length:
                freqmap[s2[l]] = freqmap.get(s2[l],0) - 1
                if freqmap[s2[l]] == 0:
                    freqmap.pop(s2[l])
                
                l += 1
            
            print(l,r,freqmap)

            if freqmap == solution:
                return True

        return False

             
                
