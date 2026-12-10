class Solution:
    def isValid(self, s: str) -> bool:
        brackets={"}":"{","]":"[",")":"("}
        stack=[]
        if s[0] in brackets:
            return False
        for i in s:
            if i in brackets:
                if stack and brackets[i]==stack[-1]:
                    stack.pop()
                    continue
                else:
                    return False
            stack.append(i)
        if not stack:
            return True
        return False