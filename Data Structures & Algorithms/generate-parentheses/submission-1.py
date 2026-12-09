class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        ans = []

        def build(n_open, n_closed):
            if n_open == n_closed == n:
                ans.append("".join(stack))
                return

            if n_open < n:
                stack.append("(")
                build(n_open + 1, n_closed)
                stack.pop()
            
            if n_closed < n_open:
                stack.append(")")
                build(n_open, n_closed + 1)
                stack.pop()

        build(0, 0)
        return ans
