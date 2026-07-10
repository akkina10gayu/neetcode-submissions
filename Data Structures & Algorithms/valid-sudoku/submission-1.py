class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            check_list = [0]*9
            for j in range(9):
                if board[i][j] != ".":
                    n = int(board[i][j])
                    if check_list[n-1]:
                        return False
                    else:
                        check_list[n-1] = 1
        
        for j in range(9):
            check_list = [0]*9
            for i in range(9):
                if board[i][j] != ".":
                    n = int(board[i][j])
                    if check_list[n-1]:
                        return False
                    else:
                        check_list[n-1] = 1
        
        check_set = {0,3,6}
        for k in check_set:
            for l in check_set:
                check_list = [0]*9
                for i in range(k, k+3):
                    for j in range(l, l+3):
                        if board[i][j] != ".":
                            n = int(board[i][j])
                            if check_list[n-1]:
                                return False
                            else:
                                check_list[n-1] = 1
        
        return True
