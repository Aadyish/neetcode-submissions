class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        visited = {}

        for i in range (len(numbers)):
            diff = target - numbers[i] 
            if diff in visited:
                if i > visited[diff]:
                    return [visited[diff] + 1, i + 1] 
                else:
                    return [i + 1, visited[diff] + 1] 

            else:
                visited[numbers[i]] = i 


        