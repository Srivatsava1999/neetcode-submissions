class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for n in tokens:
            if n == "+":
                oper2=stack.pop()
                oper1=stack.pop()
                result=oper1+oper2
                stack.append(result)
            elif n == "-":
                oper2=stack.pop()
                oper1=stack.pop()
                result=oper1-oper2
                stack.append(result)
            elif n == "*":
                oper2=stack.pop()
                oper1=stack.pop()
                result=oper1*oper2
                stack.append(result)
            elif n == "/":
                oper2=stack.pop()
                oper1=stack.pop()
                result=int(float(oper1)/oper2)
                stack.append(result)
            else:
                stack.append(int(n))
        return stack.pop()