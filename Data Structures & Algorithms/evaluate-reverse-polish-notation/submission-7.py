class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for t in tokens:
            if t == '+':
                oper1=stack.pop()
                oper2=stack.pop()
                stack.append(oper2+oper1)
            elif t == '-':
                oper1=stack.pop()
                oper2=stack.pop()
                stack.append(oper2-oper1)
            elif t == '*':
                oper1=stack.pop()
                oper2=stack.pop()
                stack.append(oper2*oper1)
            elif t == '/':
                oper1=stack.pop()
                oper2=stack.pop()
                stack.append(int(oper2/oper1))
            else:
                stack.append(int(t))
        return stack[-1]