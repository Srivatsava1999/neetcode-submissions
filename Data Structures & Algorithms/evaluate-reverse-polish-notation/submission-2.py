class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result=0
        test=[]
        for t in tokens:
            if t == '+':
                recent=0
                recent=int(test.pop())
                result=int(test[-1])+recent
                print(test.pop(),recent,result)
                test.append(result)
                continue
            if t == '-':
                recent=0
                recent=int(test.pop())
                result=int(test[-1])-recent
                print(test.pop(),recent,result)
                test.append(result)
                continue
            if t== '*':
                recent=0
                recent=int(test.pop())
                result=int(test[-1])*recent
                print(test.pop(),recent,result)
                test.append(result)
                continue
            if t=='/':
                recent=0
                recent=int(test.pop())
                result=int(int(test[-1])/recent)
                print(test.pop(),recent,result)
                test.append(result)
                continue
            test.append(t)
        print(test)
        return int(test[-1])
            
                

                
        