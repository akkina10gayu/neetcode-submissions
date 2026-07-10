class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        n = len(matrix)
        m = len(matrix[0])
        r = n*m-1
        while l<=r:
            mid = (l+r)//2
            mid_val = matrix[mid//m][mid%m]
            if mid_val == target:
                return True
            elif mid_val < target:
                l = mid + 1
            else:
                r = mid - 1
        return False