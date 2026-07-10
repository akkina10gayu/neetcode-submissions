class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        cycle = set()

        pre_dict = defaultdict(list)
        for a,b in prerequisites:
            pre_dict[a].append(b)
        
        def dfs(cor):
            if cor in cycle:
                return True
            if cor in visited:
                return False
            cycle.add(cor)
            if cor in pre_dict:
                for pre in pre_dict[cor]:
                    if dfs(pre):
                        return True
            cycle.remove(cor)
            visited.add(cor)
            return False
        
        for a,b in prerequisites:
            if a not in visited:
                if dfs(a):
                    return False
        return True