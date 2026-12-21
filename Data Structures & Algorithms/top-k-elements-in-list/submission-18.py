class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        length = len(nums) + 1
        ranking = [[] for x in range(len(nums) + 1)]
        print(ranking)
        
        count = {} # value, count

        for i in nums: 
            count[i] = count.get(i,0) + 1
        
        print(count)

        for num,cnt in count.items():
            print(num,cnt)
            ranking[cnt].append(num)

        res = []

        for i in range(len(ranking) -1,0,-1):
            for num in ranking[i]:
                res.append(num)
                if len(res) == k:
                    return res

        
            
