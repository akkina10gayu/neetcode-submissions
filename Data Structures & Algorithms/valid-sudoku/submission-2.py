class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        #  horizontal check
        for i in range(9):
            check_set = set()
            for j in range(9):
                if board[i][j]==".":
                    continue
                else:
                    x = int(board[i][j])
                if (1 <= x <= 9) and (x not in check_set):
                    check_set.add(x)
                else:
                    return False
            
        #   Vertical check 
        for j in range(9):
            check_set = set()
            for i in range(9):
                if board[i][j]==".":
                    continue
                else:
                    x = int(board[i][j])
                if (1 <= x <= 9) and (x not in check_set):
                    check_set.add(x)
                else:
                    return False
        
        # Individual boxes check
        ind_box = [0, 3, 6]
        for k_i in ind_box:
            for k_j in ind_box:
                check_set = set()
                for i in range(k_i,k_i+3):     
                    for j in range(k_j, k_j+3):
                        if board[i][j]==".":
                            continue
                        else:
                            x = int(board[i][j])
                        if (1<=x<=9) and (x not in check_set):
                            check_set.add(x)
                        else:
                            return False
        return True

                