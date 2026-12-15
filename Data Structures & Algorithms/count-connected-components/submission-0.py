class UnionFind:
    def __init__(self, n):
        self.componenets = n
        self.connected = n
        self.par = [ _ for _ in range(n)]
        self.rank = {_:0 for _ in range(n)}
    
    def find(self, n):
        if self.par[n] != n:
            self.par[n] = self.find(self.par[n])
        return self.par[n]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu == pv:
            return False
        if self.rank[pu] > self.rank[pv]:
            self.par[pv] = pu
        elif self.rank[pv] > self.rank[pu]:
            self.par[pu] = pv
        else:
            self.par[pu] = pv
            self.rank[pv] += 1
        self.connected -= 1
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unionfind = UnionFind(n)
        for u, v in edges:
            unionfind.union(u, v)
        return unionfind.connected
            

