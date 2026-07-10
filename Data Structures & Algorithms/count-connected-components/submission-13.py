class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n
        adj_list = {}
        for a,b in edges:
            if a not in adj_list:
                adj_list[a] = []
            adj_list[a] += [b]
            if b not in adj_list:
                adj_list[b] = []
            adj_list[b] += [a]
        
        cycle, visited = set(), set()
        def dfs(v):
            if v in cycle:
                return True
            if v in visited:
                return False
            cycle.add(v)
            if v in adj_list:
                for b in adj_list[v]:
                    dfs(b)
            visited.add(v)
            cycle.remove(v)
            return False
        
        count = 0
        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i)
        
        return count