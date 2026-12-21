class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l,r = 1, max(piles)
        minval = 0 
        print(l,r)

        while l < r:
            m = (l+r) // 2
            time = 0 
            for p in piles:
                if p%m != 0 :
                    time += (p//m) + 1
                else:
                    time += (p//m)
                print(time)



            print(l,m,r)
                
            if time <= h:
                r = m  
                minval = m 
            elif time > h :
                l = m + 1
            
            if l >= r:
                return r



        return minval 
                    
        
            