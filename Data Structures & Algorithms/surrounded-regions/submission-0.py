class Solution:
    def solve(self, board: List[List[str]]) -> None:
        l, b = len(board[0]), len(board)

        from collections import deque
        q = deque()

        visited = [[0]*l for _ in range(b)]
        def dfs(x,y):
            q.append((x,y))
            directions = [(1,0), (0,1), (-1,0), (0,-1)]
            while q:
                x, y = q.pop()
                if not visited[x][y]:
                    visited[x][y] = 1
                    for dx, dy in directions:
                        new_x, new_y = x+dx, y+dy
                        if -1<new_x<b and -1<new_y<l and not visited[new_x][new_y] and board[new_x][new_y]=="O":
                            q.append((new_x, new_y))
                        
        for i in range(b):
            if board[i][0]=="O" and not visited[i][0]:
                dfs(i,0)
            if board[i][l-1]=="O" and not visited[i][l-1]:
                dfs(i,l-1)
        for j in range(l):
            if board[0][j]=="O" and not visited[0][j]:
                dfs(0,j)
            if board[b-1][j]=="O" and not visited[b-1][j]:
                dfs(b-1,j)
        
        for i in range(b):
            for j in range(l):
                if board[i][j]=="O" and not visited[i][j]:
                    board[i][j] = "X"
        