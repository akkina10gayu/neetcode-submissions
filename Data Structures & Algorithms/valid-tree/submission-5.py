class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        root = {}
        for i in range(n):
            root[i] = i
        
        def find_root(x):
            if root[x]==x:
                return root[x]
            else:
                root[x] = find_root(root[x])
                return root[x]
        
        for a, b in edges:
            root1, root2 = find_root(a), find_root(b)
            if root1==root2:
                return False
            root[root2] = root1

        return len(set(root.values()))==1
        