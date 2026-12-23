class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0
        res = ''
        abs_x = abs(x)
        M = 2**31 - 1
        m = -2**31
        while abs_x > 0:
            n = abs_x % 10
            res = res + str(n)
            abs_x = abs_x // 10
        ans = int(res) if x > 0 else -int(res)
        return ans if m <= ans <= M else 0
