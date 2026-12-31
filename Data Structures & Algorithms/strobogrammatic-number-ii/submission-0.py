class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        double = {
            "0": "0",
            "1": "1",
            "8": "8",
            "6": "9",
            "9": "6"
        }

        soln = []

        def fn(lft: int, rgt: int, num: list[str]):

            # Case 1: All positions have been filled.
            if lft > rgt:
                soln.append("".join(num))
                return

            # Case 2: Only the centre position remains.
            if lft == rgt:
                for i in ["0", "1", "8"]:
                    num_ = num.copy()
                    num_[lft] = i
                    soln.append("".join(num_))
                return

            # Case 3: Two boundary positions need filling.
            for k, v in double.items():

                # A multi-digit number cannot start with zero.
                if lft == 0 and k == "0":
                    continue

                num_ = num.copy()
                num_[lft] = k
                num_[rgt] = v

                # Delegate the remaining positions.
                fn(lft + 1, rgt - 1, num_)

        fn(0, n - 1, ["0"] * n)
        return soln