class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if len(edges)+1==n:
            return 1
        if not edges:
            return n
        q = [0]
        vertices = set([i for i in range(n)])

        adj_list = {}
        for a,b in edges:
            if a not in adj_list:
                adj_list[a] = []
            adj_list[a] += [b]
            if b not in adj_list:
                adj_list[b] = []
            adj_list[b] += [a] 

        num_comp = 1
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
                    num_comp += 1
                    q.append(list(vertices)[0])
        return num_comp
