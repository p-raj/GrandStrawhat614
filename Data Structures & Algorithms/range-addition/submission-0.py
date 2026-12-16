class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        arr = [0] * length
        for start, end, val in updates:
            for i in range(start, end+1):
                arr[i] += val
        return arr