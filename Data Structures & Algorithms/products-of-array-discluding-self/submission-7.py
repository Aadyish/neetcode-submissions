class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = 1
        res = []
        zerocount = 0
        
        for i in nums:

            if i == 0:
                zerocount += 1
                continue
            total = total * i 

        for j in nums:
            if zerocount > 1:
                res.append(0)

            elif zerocount == 1:
                if j == 0:
                    res.append(total)
                else:
                    res.append(0)

            elif zerocount == 0:
                ans = int(total / j)
                res.append(ans)

        return res