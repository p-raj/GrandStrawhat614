class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        min_ = float("inf")
        for n in nums:
            if min_ > n:
                min_ = n
        return int(sum([int(x) for x in str(min_)]) % 2 == 0)
