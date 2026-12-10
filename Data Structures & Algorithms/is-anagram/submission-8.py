class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        t_list=list(t)
        s_list=list(s)
        for i in range(len(s_list)):
            if t_list[i] in s_list:
                s_list.remove(t_list[i])
            else:
                return False
        if not s_list:
            return True
            

