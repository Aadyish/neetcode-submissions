class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        max_rate = max(piles)

        best = max_rate

        low, high = 1, max_rate
        
        while low <= high:

            mid = (low + high) // 2
            # calculate time per eating rate
            time = 0 
            for i in piles:
                if i % mid == 0:
                    time += (i // mid)
                else:
                    time += (i // mid) + 1 

            if time <= h:
                if mid < best:
                    best = mid
                
                high = mid - 1 
                

            else: 
                low = mid + 1
                
        return best 
