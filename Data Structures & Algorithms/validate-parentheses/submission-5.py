class Solution:
    def isValid(self, s: str) -> bool:
        parmap={')':'(','}':'{',']':'['}
        stack=[]
        for c in s:
            if c in parmap:
                if stack and stack[-1]==parmap[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        if not stack:
            return True
        else:
            return False


        