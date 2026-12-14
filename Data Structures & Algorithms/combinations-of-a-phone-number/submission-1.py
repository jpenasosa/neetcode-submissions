class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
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

        ans = []
        if not digits:
            return ans

        chars = []
        def dfs(i):
            if i == len(digits):
                ans.append("".join(chars))
                return
            
            for char in letters[digits[i]]:
                chars.append(char)
                dfs(i+1)
                chars.pop()

        dfs(0)
        return ans
