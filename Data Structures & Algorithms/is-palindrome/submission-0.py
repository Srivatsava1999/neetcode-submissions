class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        al_str=re.sub(r'[^a-zA-Z0-9]', '',s)
        op_str=al_str.lower()
        length=len(op_str) - 1
        flag=0
        for i in range(len(op_str)):
            flag=i
            if i<(length-i):
                if op_str[i] == op_str[length - i]:
                    continue
            break
        print(flag)
        if flag == int(len(op_str)//2):
            return True
        return False