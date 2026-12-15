class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowLow,rowHigh = 0, len(matrix)-1
        colLow, colHigh = 0, len(matrix[0])-1
        rowMid = 0
        #idea is to find the row first then search the column
        while rowLow <= rowHigh:
            rowMid = rowLow + (rowHigh-rowLow)//2 
            if matrix[rowMid][0] == target: 
                return True
            elif matrix[rowMid][0] > target:
                rowHigh = rowMid - 1
            else:
                rowLow = rowMid + 1 
        
        if rowLow == 0: return False
        rowMid = rowLow-1
            
        
        # search the column
        while colLow <= colHigh:
            colMid = colLow + (colHigh-colLow)//2 
            if matrix[rowMid][colMid] == target: 
                return True
            elif matrix[rowMid][colMid] > target:
                colHigh = colMid - 1
            else:
                colLow = colMid + 1 

        return False
        


        