class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list=list(s)
        t_list=list(t)
        if(len(s_list)!=len(t_list)):
            return False
        for s in s_list:
            if s in t_list:
                t_list.remove(s)
            else:
                continue
        return not len(t_list)
            

