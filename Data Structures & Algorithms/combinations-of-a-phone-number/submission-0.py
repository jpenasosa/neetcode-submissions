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

        def dfs(i, path):
            if i == len(digits):
                ans.append("".join(path))
                return
            
            for char in letters[digits[i]]:
                path.append(char)
                dfs(i+1, path)
                path.pop()

        dfs(0, [])
        return ans