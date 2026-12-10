class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s_list=list(s)
        for c in s:
            if not ((ord('a')<=ord(c)<=ord('z')) or (ord('0')<=ord(c)<=ord('9'))):
                s_list.remove(c)
        pal=True
        l,r=0,len(s_list)-1
        while l<r:
            if not (s_list[l]==s_list[r]):
                pal=False
                break
                
            l+=1
            r-=1
                
        return pal
            