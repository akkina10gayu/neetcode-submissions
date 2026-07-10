class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        l, b = len(grid[0]), len(grid)
        from collections import deque
        q = deque()

        land_count = 0
        for i in range(b):
            for j in range(l):
                if grid[i][j] == 0:
                    q.append((i,j))
                elif grid[i][j] == 2147483647:
                    land_count += 1
        
        dist = 0
        while q and land_count>0:
            dist += 1
            directions = [(1,0), (0,1), (-1,0), (0,-1)]
            for _ in range(len(q)):
                x,y = q.popleft()
                for dx, dy in directions:
                    new_x, new_y = x+dx, y+dy
                    if -1<new_x<b and -1<new_y<l and grid[new_x][new_y]==2147483647:
                        grid[new_x][new_y] = dist
                        q.append((new_x,new_y))
                        land_count -= 1
        
        

