class Solution:
    
    def encode(self, strs: List[str]) -> str:
        combine=''
        for word in strs:
            combine+=(str(len(word))+'#'+word)
        print(combine)
        return combine
    def decode(self, s: str) -> List[str]:
        strs=[]
        l=0
        while l<len(s):
            r=l
            while s[r]!='#':
                r+=1
            length=int(s[l:r])
            l=r+1
            r=l+length
            word=s[l:r]
            strs.append(word)
            l=r
        return strs
        