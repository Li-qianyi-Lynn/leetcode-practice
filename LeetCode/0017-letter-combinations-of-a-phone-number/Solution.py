class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        res = []
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        def backtracking(idx, path) :
            if len(path) == len(digits):
                res.append("".join(path))
                return
            possible_letters = letters[digits[idx]]
            for l in possible_letters:
                path.append(l)
                backtracking(idx+1, path)
                path.pop()
        backtracking(0,[])
        return res



        