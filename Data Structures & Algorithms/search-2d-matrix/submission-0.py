class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r = len(matrix)
        c = len(matrix[0])
        p = 0 
        q = r * c - 1
        while p <= q:
            mid = (p+q)//2
            row = mid //c
            col = mid % c
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                p = mid + 1
            else:
                q = mid - 1
        return False