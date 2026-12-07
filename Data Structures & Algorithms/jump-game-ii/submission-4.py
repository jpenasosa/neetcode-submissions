class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums) - 1

        l = r = 0
        jumps = 0
        while r < n:
            max_jump = max((i + nums[i]) for i in range(l, r + 1))
            l = r + 1
            r = max_jump
            jumps += 1

        return jumps
