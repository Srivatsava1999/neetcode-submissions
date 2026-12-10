class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def charin(s):
            compare=list(s1)
            for c in s:
                if c in compare:
                    compare.remove(c)
                    continue
                return 0
            return 1

        l=0
        r=len(s1)
        temp=1
        while r<=len(s2):
            temp=charin(s2[l:r])
            if temp==1:
                return True
            l+=1
            r+=1
        return False
        