class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {k: [] for k in range(numCourses)}
        for a, b in prerequisites:
            adj[a].append(b)
        visit = set()
        
        def dfs(src):
            if src in visit:
                return False
            if adj[src] == []:
                return True
            
            visit.add(src)
            for n in adj[src]:
                if not dfs(n):
                    return False
            
            visit.remove(src)
            adj[src] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True