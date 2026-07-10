class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n
        vertices = set([i for i in range(n)])
        adj_list = defaultdict(list)
        for a,b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)
        
        from collections import deque
        q = deque()

        component_count = 1
        q.append(0)
        while q:
            v = q.pop()
            if v in vertices:
                vertices.remove(v)
                if v in adj_list:
                    for b in adj_list[v]:
                        if b in vertices:
                            q.append(b)
            
            if not q:
                if vertices:
                    q.append(list(vertices)[0])
                    component_count += 1

        return component_count
