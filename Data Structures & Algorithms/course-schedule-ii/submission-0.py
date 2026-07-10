class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        visited = set()
        cycle = set()
        course_sorted = []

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
            course_sorted.append(cor)
            return False
        
        for a,b in prerequisites:
            if a not in visited:
                if dfs(a):
                    return []
        
        for i in range(numCourses):
            if i not in course_sorted:
                course_sorted.append(i)
        
        return course_sorted