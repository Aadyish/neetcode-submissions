class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        n = len(matrix[0])
        m = len(matrix)
        #middle matrix
        
        top = 0 
        bot = m - 1 

        while top <= bot:
            mid = (top + bot) // 2

            if matrix[mid][0] > target:
                bot = mid - 1
            
            elif matrix[mid][n-1] < target:
                top = mid + 1

            else: 
                break 
        
        else: 
            return False 
            


        row = matrix[mid]

        left, right = 0, n -1 

        while left <= right:

            mid = (left + right) // 2

            if row[mid] > target:
                right = mid - 1
            elif row[mid] < target:
                left = mid + 1
            else:
                return True

        return False 
            

