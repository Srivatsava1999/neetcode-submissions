class Solution:
    def isPalindrome(self, s: str) -> bool:
        l,r=0, len(s)-1
        while l<r:
            while l<r and not self.alphaNum(s[l]):
                l+=1
            while r>l and not self.alphaNum(s[r]):
                r-=1
            if s[l].lower()!=s[r].lower():
                return False
            l,r=l+1,r-1
        return True
        
    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or 
                ord('a') <= ord(c) <= ord('z') or 
                ord('0') <= ord(c) <= ord('9'))
        # s=s.lower()
        # s_list=list(s)
        # for c in s:
        #     if not ((ord('a')<=ord(c)<=ord('z')) or (ord('0')<=ord(c)<=ord('9'))):
        #         s_list.remove(c)
        # pal=True
        # l,r=0,len(s_list)-1
        # while l<r:
        #     if not (s_list[l]==s_list[r]):
        #         pal=False
        #         break
                
        #     l+=1
        #     r-=1
                
        # return pal
            