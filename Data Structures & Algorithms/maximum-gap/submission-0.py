class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return 0
        nums.sort()
        diff = float("-inf")
        for i in range(1, len(nums)-1):
            diff = max(diff, nums[i]-nums[i+1], nums[i+1]-nums[i])
        return diff
