class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        l=0
        counts1=[0]*26
        counts2=[0]*26
        for i in range(len(s1)):
            counts1[ord('z')-ord(s1[i])]+=1
            counts2[ord('z')-ord(s2[i])]+=1
        matches=0
        for i in range(26):
            matches+=1 if counts1[i]==counts2[i] else 0
        for r in range(len(s1),len(s2)):
            if matches==26:
                return True
            index=ord('z')-ord(s2[r])
            counts2[index]+=1
            if counts1[index]==counts2[index]:
                matches+=1
            elif counts1[index]+1==counts2[index]:
                matches-=1
            
            index=ord('z')-ord(s2[l])
            counts2[index]-=1
            if counts1[index]==counts2[index]:
                matches+=1
            elif counts1[index]-1==counts2[index]:
                matches-=1
            l+=1
        return matches==26
            
            

        




        

        
        
        # def charin(s):
        #     compare=list(s1)
        #     for c in s:
        #         if c in compare:
        #             compare.remove(c)
        #             continue
        #         return 0
        #     return 1

        # l=0
        # r=len(s1)
        # temp=1
        # while r<=len(s2):
        #     temp=charin(s2[l:r])
        #     if temp==1:
        #         return True
        #     l+=1
        #     r+=1
        # return False
        