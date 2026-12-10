class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l=0
        char=set()
        maxlen=0
        for r in range(len(s)):
            while s[r] in char:
                char.remove(s[l])
                l+=1
            char.add(s[r])
            maxlen=max(maxlen,(r-l)+1)
        return maxlen
        # def nonrepeating(i):
        #     strlst=[]
        #     while i<len(s) and s[i] not in strlst:
        #         strlst.append(s[i])
        #         i+=1
        #     return ''.join(strlst)


        # l=0
        # hashmap={}
        # maxlen=0
        # while l<len(s):
        #     n=nonrepeating(l)
        #     if n not in hashmap:
        #         hashmap[n]=len(n)
        #         maxlen=max(maxlen,len(n))
        #     l+=1
            
        # return maxlen
        