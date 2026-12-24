class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        count = {}
        left = best = max_freq = 0

        for right in range(len(nums)):
            x = nums[right]
            count[x] = count.get(x, 0) + 1
            max_freq = max(max_freq, count[x])

            while (right - left + 1) - max_freq > k:
                count[nums[left]] -= 1
                left += 1

            best = max(best, max_freq)
        return best