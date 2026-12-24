class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        positions = defaultdict(list)
        for i, x in enumerate(nums):
            positions[x].append(i)

        res = 0
        for pos in positions.values():
            l = 0
            for r in range(len(pos)):
                while pos[r] - pos[l] - (r - l) > k:
                    l += 1
                res = max(res, r - l + 1)
        return res
