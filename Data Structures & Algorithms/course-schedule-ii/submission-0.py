class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {k: [] for k in range(numCourses)}
        for a, b in prerequisites:
            adj[b].append(a) 
        
        visited = set()
        visiting = set()
        res = []

        def dfs(node):
            if node in visiting:
                return False
            if node in visited:
                return True
            visiting.add(node)

            for nei in adj[node]:
                if not dfs(nei):
                    return False
            visiting.remove(node)
            visited.add(node)
            res.append(node)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
                
        res.reverse()
        return res
