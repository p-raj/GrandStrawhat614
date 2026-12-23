class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        wc = defaultdict(int)
        for word in s1.split() + s2.split():
            wc[word] += 1

        return [k for k,v in wc.items() if v == 1]