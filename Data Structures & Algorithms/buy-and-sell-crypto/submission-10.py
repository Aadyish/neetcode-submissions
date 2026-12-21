class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        
        
        i = 0
        buy = 0
        cur = 0

        while i + 1 < len(prices) :

            profit = prices[i+1] - prices[buy]
            

            if profit < 0:
                buy = i + 1
            
            if cur < profit:
                cur = profit

            print(buy,profit,cur)

            i += 1

        print(cur)
        
        
        return cur

