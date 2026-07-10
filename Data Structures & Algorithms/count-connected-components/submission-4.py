class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n
        from collections import deque
        q = deque()

        vertices = [i for i in range(n)]
        adj_list = {}
        for edge in edges:
            a, b = edge[0], edge[1]
            if a not in adj_list:
                adj_list[a] = []
            adj_list[a] += [b]
            if b not in adj_list:
                adj_list[b] = []
            adj_list[b] += [a]
        
        components = 1
        q.append(vertices[0])

        while q:
            v = q.pop()
            if v in vertices:
                vertices.remove(v)
                if v in adj_list:
                    for vi in adj_list[v]:
                        if vi in vertices:
                            q.append(vi)
            if not q:
                if vertices:
                    q.append(vertices[0])
                    components  += 1
        return components
