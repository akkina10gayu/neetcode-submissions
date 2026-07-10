class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n
        if len(edges)==1:
            return 1

        from collections import deque
        q = deque()
        connected_cmp = 1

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
        
        q.append(list(vertices)[0])
        while q:
            x = q.popleft()
            if x in vertices:
                vertices.remove(x)
                if x in adj_list:
                    for y in adj_list[x]:
                        if y in vertices:
                            q.append(y)
            
            if not q:
                if vertices:
                    q.append(list(vertices)[0])
                    connected_cmp += 1
        return connected_cmp
        