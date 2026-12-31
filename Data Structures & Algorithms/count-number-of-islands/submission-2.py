from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_count = 0

        def dfs(x,y):
            q=deque()
            grid[x][y] = "0"
            q.append((x,y))
            directions = [(1,0), (-1, 0), (0, 1), (0,-1)]
            while q:
                x, y = q.pop()
                for d_x, d_y in directions:
                    x_new = x+d_x
                    y_new = y+d_y
                    if -1<x_new<len(grid) and -1<y_new<len(grid[0]) and grid[x_new][y_new] == "1":
                        grid[x_new][y_new] = "0"
                        q.append((x_new, y_new))
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    island_count += 1
                    dfs(i,j)
        
        return island_count