class Solution:
    def isDecomposable(self, s: str) -> bool:
        lft = 0
        rgt = 0
        h = {}
        two_done = False
        while lft < len(s):
            rgt = lft
            while rgt < len(s) and s[rgt] == s[lft]:
                rgt += 1
            if rgt - lft not in (2,3,5):
                return False
            if rgt - lft == 5:
                two_done = True
            if rgt - lft == 2 and two_done:
                return False
            if rgt - lft == 2 and not two_done:
                two_done = True
            h[s[lft]] = rgt - lft
            lft = rgt
        return two_done