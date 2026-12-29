class Solution:
    def isValid(self, s: str) -> bool:
        closeB = {')' : '(', '}' : '{', ']' : '['}
        res = []
        for c in s:
            if c in closeB:
                if res and res[-1] == closeB[c]:
                    res.pop()
                else:
                    return False
            else: # open braces
                res.append(c)
        return True if not res else False