class Solution:
    def checkValidString(self, s: str) -> bool:
        par = []
        star = []

        for i, c in enumerate(s):
            if c == "(":
                par.append(i)
            elif c == "*":
                star.append(i)
            else:
                if not par and not star:
                    return False
                
                if par:
                    par.pop()
                else:
                    star.pop()

        
        if len(par) > len(star):
            return False
        
        while par:
            if par.pop() > star.pop():
                return False

        return True