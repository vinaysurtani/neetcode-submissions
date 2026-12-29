class Solution:
    def isValid(self, s: str) -> bool:
        closeB = {')' : '(', '}' : '{', ']' : '['}
        res = []
        for c in s:
            if c in closeB.keys() and not res:
                return False
            elif c in closeB.keys() and res[-1] == closeB[c]:
                res.pop()
            elif c in closeB.keys() and res[-1] != closeB[c]:
                return False
            else: # open braces
                res.append(c)
            #print(c, res)
        if res == []:
            return True 
        else:
            return False        
            