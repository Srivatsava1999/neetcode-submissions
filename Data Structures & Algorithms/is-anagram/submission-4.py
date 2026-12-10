class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len=len(s)
        t_len=len(t)
        if s_len!=t_len:
            return False
        t_list=list(t)
        s_list=list(s)
        for a in s_list:
            for b in t_list:
                if a==b:
                    print(b)
                    t_list.remove(b)
                    break
                else:
                    continue
        if not t_list:
            return True
        else:
            print(t_list)
            return False

