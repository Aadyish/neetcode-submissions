class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l, r = 0, len(numbers) -1 
        print(numbers)

        while numbers[l] + numbers[r] != target:
            print(numbers[l],numbers[r])
            if numbers[l] + numbers[r] > target:
                r -= 1
            if numbers[l] + numbers[r] < target:
                l += 1
        
        return [l+1,r+1]