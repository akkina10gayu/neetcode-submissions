class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n

        not_visited = set([i for i in range(n)])
        adj_list = {}
        for a,b in edges:
            if a not in adj_list:
                adj_list[a] = []
            adj_list[a] += [b]
            if b not in adj_list:
                adj_list[b] = []
            adj_list[b] += [a]
        
        from collections import deque
        q = deque()

        q.append(0)
        count = 1
        while q:
            v = q.pop()
            if v in not_visited:
                not_visited.remove(v)
                if v in adj_list:
                    for b in adj_list[v]:
                        q.append(b)
            if not q:
                if not_visited:
                    count += 1
                    q.append(list(not_visited)[0])
        
        return count

            

            
