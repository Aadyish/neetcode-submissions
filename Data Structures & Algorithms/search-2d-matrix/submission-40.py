class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        l,r = 0,len(matrix) * len(matrix[0]) -1

        # print(l,r)
        while l <= r:
            m = (l+r) // 2
            mrow = m // len(matrix[0])
            mcol = m % len(matrix[0])

            print(l,m,r)
            print(mrow,mcol)


            if matrix[mrow][mcol] < target:
                l = m + 1
            elif matrix[mrow][mcol] > target:
                r = m - 1
            else:
                return True
        
        return False


        
        
        


                    
            