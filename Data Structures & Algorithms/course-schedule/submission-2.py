class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = { _ : [] for _ in range(numCourses)}
        for a, b in prerequisites:
            adj[b].append(a)
        
        visiting = set()

        def dfs(n):
            if n in visiting:
                return False
            if adj[n] == []:
                return True
            
            visiting.add(n)
            for nei in adj[n]:
                if not dfs(nei):
                    return False
            visiting.remove(n)
            adj[n] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True

