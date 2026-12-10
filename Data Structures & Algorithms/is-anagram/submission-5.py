class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len=len(s)
        t_len=len(t)
        if s_len!=t_len:
            return False
        t_count={}
        s_count={}
        for i in range(len(s)):
            s_count[s[i]]=1+s_count.get(s[i],0)
            t_count[t[i]]=1+t_count.get(t[i],0)
        return s_count==t_count


