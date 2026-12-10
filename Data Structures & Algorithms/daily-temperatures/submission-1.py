class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[0]*len(temperatures)
        stack=[]
        for i,a in enumerate(temperatures):
            while stack and a>stack[-1][0]:
                stackT,stackInd=stack.pop()
                result[stackInd]=i-stackInd
            stack.append([a,i])
        return result
        # for i in range(len(temperatures)):
        #     if i==len(temperatures)-1:
        #         result.append(0)
        #         break
        #     j=i+1
        #     while j<len(temperatures):
        #         if temperatures[j]>temperatures[i]:
        #             result.append(j-i)
        #             break
        #         elif j==len(temperatures)-1:
        #             result.append(0)
        #             break
        #         else:
        #             j+=1
        # return result