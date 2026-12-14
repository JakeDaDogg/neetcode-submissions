class unionFind:
    def __init__(self, n) -> None:
        self.comps = n
        self.Parent = [ _ for _ in range(n)]
        self.Rank = {_ : 0 for _ in range(n)}

    def find(self, n):
        if self.Parent[n] != n:
            self.Parent[n] = self.find(self.Parent[n])
        return self.Parent[n]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False
        
        if self.Rank[pu] > self.Rank[pv]:
            self.Parent[pv] = pu
        elif self.Rank[pv] > self.Rank[pu]:
            self.Parent[pu] = pv
        else:
            self.Parent[pu] = pv
            self.Rank[pv] += 1

        return True


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        unionfind = unionFind(n)
        for u, v in edges:
            if not unionfind.union(u, v):
                return False
        
        return True
