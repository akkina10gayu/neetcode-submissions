class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        root = {}
        for i in range(1,len(edges)+1):
            root[i] = i
        
        def find_root(x):
            if root[x] == x:
                return root[x]
            else:
                root[x] = find_root(root[x])
                return root[x]
        
        for a,b in edges:
            root1, root2 = find_root(a), find_root(b)
            if root1 == root2:
                return [a,b]
            root[root2] = root1
            