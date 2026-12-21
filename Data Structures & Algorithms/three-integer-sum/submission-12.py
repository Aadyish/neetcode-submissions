class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = set()

        nums.sort()

        for i in range(0, len(nums)):

            j = i + 1
            k = len(nums) - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]
                if total == 0:
                        res.add((nums[i],nums[j],nums[k]))
                        k -= 1
                        j += 1

                elif total > 0:
                    k -= 1
                else:
                    j += 1
                


        return [list(triplet) for triplet in res]