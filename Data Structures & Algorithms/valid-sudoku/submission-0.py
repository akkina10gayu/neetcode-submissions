class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9): #check Horizontal
            check_list = []
            for j in range(9):
                if board[i][j] != ".":
                    val = int(board[i][j])
                    if val in check_list:
                        return False
                    else:
                        check_list.append(val)
            if check_list:
                if not (min(check_list)>=1 or max(check_list)<=9):
                    return False
        
        for j in range(9): #check Vertical
            check_list = []
            for i in range(9):
                if board[i][j] != ".":
                    val = int(board[i][j])
                    if val in check_list:
                        return False
                    else:
                        check_list.append(val)
            if check_list:
                if not (min(check_list)>=1 or max(check_list)<=9):
                    return False


        itr = [0,3,6]
        for itr_i in itr:
            for itr_j in itr:
                check_list = []
                for i in range(itr_i, itr_i+3):
                    for j in range(itr_j, itr_j+3):
                        if board[i][j] != ".":
                            val = int(board[i][j])
                            if val in check_list:
                                return False
                            else:
                                check_list.append(val)
                if check_list:
                    if not (min(check_list)>=1 or max(check_list)<=9):
                        return False
        return True
            
