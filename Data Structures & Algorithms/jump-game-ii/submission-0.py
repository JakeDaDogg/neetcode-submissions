class Solution:
    def jump(self, nums: List[int]) -> int:
        c = [float('inf')] * len(nums)
        c[-1] = 0

        for i in range(len(nums)-2, -1, -1):
            minjump = float('inf')
            for j in range(1, min(nums[i] + 1, len(nums) - i)):
                minjump = min(c[i + j], minjump)
            c[i] = 1 + minjump
        
        return c[0]