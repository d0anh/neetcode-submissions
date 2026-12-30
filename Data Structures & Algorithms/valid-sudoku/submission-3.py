class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # idea here is to check every single cell
        # if its . continue 
        # else check if the number already exist in the row/col/board
        # return False
        # else add it to the row, col and board 

        # use set is the fastest way to check if the number is exist or nah 
        row = defaultdict(set)
        col = defaultdict(set)
        square = defaultdict(set)

        for r in range(9): 
            for c in range(9): 
                # if . continue 
                if board[r][c] == ".": 
                    continue 
                
                if (board[r][c] in row[r] or 
                    board[r][c] in col[c] or 
                    board[r][c] in square[(r // 3, c // 3)]): 
                        return False
                
                row[r].add(board[r][c])
                col[c].add(board[r][c])
                square[(r // 3, c // 3)].add(board[r][c])
        
        return True