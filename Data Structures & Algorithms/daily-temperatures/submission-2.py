class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[]
        temp=0
        for i,a in enumerate(temperatures):
            j=i+1
            flag=0
            while j<len(temperatures):
                if a<temperatures[j]:
                    result.append(j-i)
                    flag=1
                    break
                else:
                    j+=1
            if flag==1:
                continue
            result.append(0)
        return result