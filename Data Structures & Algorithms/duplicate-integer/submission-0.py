class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        flag=False
        for n in nums:
            seq=nums.index(n) + 1
            for t in nums[seq:]:
                if(n==t):
                    flag=True
                    return flag
                else:
                    continue
        return flag
        
