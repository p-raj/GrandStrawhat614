class Solution:
    def minimumPushes(self, word: str) -> int:
        counts = [0] * 26
        delta = ord('a')
        for ch in word:
            idx = ord(ch) - delta
            counts[idx] += 1
        counts.sort(reverse=True)
        slot = [1] * 8
        slot_idx = 0
        res = 0
        for count in counts:
            res += count * slot[slot_idx]
            slot[slot_idx] += 1
            slot_idx += 1
            slot_idx %= 8
        return res
