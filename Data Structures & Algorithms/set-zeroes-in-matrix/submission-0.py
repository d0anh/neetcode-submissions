class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # if there is one 0, set that as true
        # then we iterate, if we see one true, we will iterate through the entire array 
        # and then convert all that into 0
        
        row, col = len(matrix), len(matrix[0])
        r, c = [False] * row, [False] * col

        for i in range(row): 
            for j in range(col): 
                if matrix[i][j] == 0:
                    r[i] = True
                    c[j] = True

        for i in range(row): 
            for j in range(col): 
                if r[i] or c[j]: 
                    matrix[i][j] = 0