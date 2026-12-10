class Solution:
    def isValid(self, s: str) -> bool:
        Map = {")":"(","}":"{","]":"["}
        stack=deque()
        for c in s:
            if c not in Map:
                stack.append(c)
                continue
            elif not stack or stack[-1]!=Map[c]:
                return False
            stack.pop()
        return not stack
        # length=len(s)
        # if length%2!=0:
        #     return False
        # reverse_stack=deque(s[i] for i in range(len(s) - 1, -1, -1))
        # print(reverse_stack)
        # for i in range(length//2):
        #     element=reverse_stack[(length-1)-i]
        #     print(element,s[i])
        #     if s[i]==element:
        #     # if ((s[i]=='(' and element == ')') or (s[i]=='{' and element=="}") or (s[i]=='[' and element == ']')):
        #         deleted=reverse_stack.pop()
        #         print(deleted)
        #         continue
        #     else:
        #         return False
        # return True


        