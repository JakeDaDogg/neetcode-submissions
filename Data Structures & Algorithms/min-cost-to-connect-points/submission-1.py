class UnionFind:
    def __init__(self, n) -> None:
        self.parent = {i : i for i in range(n)}
        self.rank = {i : 0 for i in range(n)}
    def find(self, n):
        if self.parent[n] != n:
            self.parent[n] = self.find(self.parent[n])
        return self.parent[n]
    def union(self, u, v):
        p_u = self.find(u)
        p_v = self.find(v)
        if p_u == p_v:
            return False
        if self.rank[p_u] < self.rank[p_v]:
            self.parent[p_u] = p_v
        elif self.rank[p_u] > self.rank[p_v]:
            self.parent[p_v] = p_u
        else:
            self.parent[p_v] = p_u
            self.rank[p_u] += 1
        return True

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dsj = UnionFind(n)
        edges = []
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                heapq.heappush(edges, [dist, i, j])
        
        cost = 0
        while edges:
            dist, i, j = heapq.heappop(edges)
            if dsj.union(i, j):
                cost += dist
            else:
                continue
        
        return cost



        
            

        