class Solution:

    def encode(self, strs: List[str]) -> str:
        encode=""
        for s in strs:
            encode=encode+str(len(s))+'#'+s
        return encode
    def decode(self, s: str) -> List[str]:
        p=0
        decode=[]
        while p<len(s):
            l=p
            while s[l]!='#':
                l+=1
            length=int(s[p:l])
            p=l+1
            l=p+length
            decode.append(s[p:l])
            p=l
        return decode



        
        