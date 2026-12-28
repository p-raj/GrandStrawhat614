class Solution:
    def addBoldTag(self, s: str, words: list[str]) -> str:
        n = len(s)
        bold = [False] * n
        end = 0

        for i in range(n):
            for word in words:
                if s.startswith(word, i):
                    end = max(end, i + len(word))

            # Is this character covered by any previous match?
            bold[i] = i < end

        ans = []

        for i in range(n):
            if bold[i] and (i == 0 or not bold[i - 1]):
                ans.append("<b>")

            ans.append(s[i])

            if bold[i] and (i == n - 1 or not bold[i + 1]):
                ans.append("</b>")

        return "".join(ans)