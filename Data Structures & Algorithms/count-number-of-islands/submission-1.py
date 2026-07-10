from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        island = 0
        b,l = len(grid), len(grid[0])
        q = deque()

        def dfs(x,y):
            q.append((x,y))
            grid[x][y] = "0"
            directions = [(1,0), (0,1), (-1,0), (0,-1)]

            while q:
                x,y = q.pop()
                for dx, dy in directions:
                    new_x, new_y = x+dx, y+dy
                    if -1<new_x<b and -1<new_y<l and grid[new_x][new_y]=="1":
                        q.append((new_x,new_y))
                        grid[new_x][new_y] = "0"

        for i in range(b):
            for j in range(l):
                if grid[i][j] == "1":
                    island += 1
                    dfs(i,j)

        return island
        