class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preM = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preM[crs].append(pre)
        visiting = set()
        def dfs(crs):
            if crs in visiting: return False

            if preM[crs] == []:
                return True
            
            visiting.add(crs)
            for pre in preM[crs]:
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            preM[crs] = []
            return True
        for i in range(numCourses):
            if not dfs(i): return False
        return True