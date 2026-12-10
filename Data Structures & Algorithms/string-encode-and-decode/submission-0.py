class Solution:
    
    def encode(self, strs: List[str]) -> str:
        back_up_str=strs
        combine_str=""
        for s in strs:
            combine_str+=str(len(s))+" "+s
        return combine_str
    def decode(self, s: str) -> List[str]:
        i=0
        separated_list=[]
        while i<len(s):
            j=i
            while s[j] != " ":
                j = j+1
            length=int(s[i:j])
            i=j+1
            print(i)
            j=i+length
            separated_list.append(s[i:j])
            i=j
        return separated_list