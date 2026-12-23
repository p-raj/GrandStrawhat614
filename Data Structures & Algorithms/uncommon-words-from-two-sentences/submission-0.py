class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        w = set()
        for word in s1.split() + s2.split():
            if word in w:
                w.remove(word)
                continue
            w.add(word)
        return list(w)