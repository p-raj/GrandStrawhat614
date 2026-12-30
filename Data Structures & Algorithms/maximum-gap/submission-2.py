class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = min(nums), max(nums)
        if n < 2 or lo == hi:
            return 0

        size = max(1, (hi - lo) // (n - 1))
        count = (hi - lo) // size + 1
        bucket_min = [math.inf] * count
        bucket_max = [-math.inf] * count
        for x in nums:
            b = (x - lo) // size
            bucket_min[b] = min(bucket_min[b], x)
            bucket_max[b] = max(bucket_max[b], x)

        best = 0
        prev = lo
        for b in range(count):
            if bucket_min[b] == math.inf:
                continue
            best = max(best, bucket_min[b] - prev)
            prev = bucket_max[b]
        return best
