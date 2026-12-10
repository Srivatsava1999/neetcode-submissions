class Solution:
    def isValid(self, s: str) -> bool:
        s_list=list(s)
        brackets={"}":"{","]":"[",")":"("}
        stack=[]
        if s_list[0] in brackets:
            return False
        for i in s_list:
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