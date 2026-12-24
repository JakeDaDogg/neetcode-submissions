class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0 or len(nums) < 2:
            return False
        target = sum(nums) // 2
        sums = set([0])

        for i in range(len(nums)):
            next_sums = set(sums)
            for s in sums:
                if s + nums[i] == target:
                    return True
                if s + nums[i] < target:
                    next_sums.add(s + nums[i])
            sums = next_sums
        
        return False