class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        arr = [0] * length
        for start, end, val in updates:
            arr[start] += val
            if end < length - 1:
                arr[end+1] += (-1*val)
            # contribution ends here
            # arr[end]

        pf_ = 0
        for i in range(length):
            pf_ += arr[i]
            arr[i] = pf_

        return arr