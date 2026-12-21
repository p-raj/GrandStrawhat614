class Solution:
    def coloredCells(self, n: int) -> int:
        return ((n-1)*(n-2))*2 + 4 * (n-1) + 1
