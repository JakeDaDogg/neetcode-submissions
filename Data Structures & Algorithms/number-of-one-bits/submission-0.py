class Solution:
    def hammingWeight(self, n: int) -> int:
        res = [0]*32
        for i in range(32):
            res[i] = n % 2
            n = n // 2
        
        return sum(res)