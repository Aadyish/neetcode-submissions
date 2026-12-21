class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix,suffix,res= [],[], []
        total = 1
        val = 0 

        for i in nums:
            total = total * i 
            prefix.append(total)
        
        total = 1

        for j in range(len(nums)-1, -1, -1):
            total = total * nums[j]
            suffix.append(total)

        suffix.reverse()
        
        print(prefix)
        print(suffix)
        for x in range (len(nums)):
            prefixval,suffixval = 1,1
            # print(x)
            if x == 0:
                prefixval = 1
                suffixval = suffix[x+1]
            elif x == len(nums)-1:
                suffixval = 1
                prefixval = prefix[x-1]
            else: 
                prefixval = prefix[x-1]
                suffixval = suffix[x+1]
            
            print(prefixval,suffixval)
            val = prefixval*suffixval
            res.append(val)

        return res

            

        

       