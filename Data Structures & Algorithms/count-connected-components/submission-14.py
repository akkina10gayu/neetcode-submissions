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
        
        not_visited = set([i for i in range(n)])
        from collections import deque
        q = deque()

        count = 1
        q.append(0)
        while q:
            v = q.popleft()
            if v in not_visited:
                not_visited.remove(v)
                if v in adj_list:
                    for b in adj_list[v]:
                        q.append(b)
            
            if not q:
                if not_visited:
                    q.append(list(not_visited)[0])
                    count += 1
        
        return count