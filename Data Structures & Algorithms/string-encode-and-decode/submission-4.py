class Solution:
    
    def encode(self, strs: List[str]) -> str:
        combine=''
        for s in strs:
            l=str(len(s))
            combine=combine+l+'#'+s
        return combine
    def decode(self,s:str)->List[str]:
        decoded=[]
        l=0
        while l<len(s):
            r=l
            while s[r]!='#':
                r+=1
            length=int(s[l:r])
            l=r+1
            r=l+length
            word=s[l:r]
            decoded.append(word)
            l=r
        return decoded

            

        
        