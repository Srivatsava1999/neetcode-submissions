class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        par={'}':'{',']':'[',')':'('}
        for c in s:
            if not stack:
                if c in par.values():
                    stack.append(c)
                else:
                    return False
            elif stack:
                if c in par.values():
                    stack.append(c)
                elif stack[-1]==par[c]:
                    stack.pop()
                else:
                    return False
        return not stack