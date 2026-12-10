class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # al_str=re.sub(r'[^a-zA-Z0-9]', '',s)
        # op_str=al_str.lower()
        # length=len(op_str) - 1
        # flag=0
        # for i in range(len(op_str)):
        #     flag=i
        #     if i<(length-i):
        #         if op_str[i] == op_str[length - i]:
        #             continue
        #     break
        # print(flag)
        # if flag == int(len(op_str)//2):
        #     return True
        # return False
        l=0
        r=len(s)-1
        while l<r:
            while l<r and not self.alphanum(s[l]):
                l+=1
            while r>l and not self.alphanum(s[r]):
                r-=1
            if s[l].lower() != s[r].lower():
                return False
            l=l+1
            r=r-1
        return True

    def alphanum(self, c):
        return (ord('A')<=ord(c)<=ord('Z') or
                ord('a')<=ord(c)<=ord('z') or
                ord('0')<=ord(c)<=ord('9'))