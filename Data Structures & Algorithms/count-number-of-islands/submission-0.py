class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        from collections import deque
        q = deque()

        l = len(grid[0])
        b = len(grid)
        land = []
        for i in range(b):
            for j in range(l):
                if grid[i][j] == "1":
                    land.append((i,j))
        visited = []

        if not land:
            return 0

        q.append(land[0])
        island_count = 1

        while q:
            x,y = q.popleft()
            if (x,y) not in visited:
                visited.append((x,y))
                if x+1<b and (x+1,y) in land and (x+1,y) not in visited:
                    q.append((x+1,y))
                if y+1<l and (x,y+1) in land and (x,y+1) not in visited :
                    q.append((x,y+1))
                if x-1>=0 and (x-1,y) in land and (x-1,y) not in visited:
                    q.append((x-1, y))
                if y-1>= 0 and (x,y-1) in land and (x,y-1) not in visited:
                    q.append((x,y-1))
            
            if not q:
                # return 6
                remaining_land = [lnd for lnd in land if lnd not in visited]
                if remaining_land:
                    q.append(remaining_land[0])
                    island_count += 1

        return island_count