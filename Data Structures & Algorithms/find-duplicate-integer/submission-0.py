class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        val_set=set()
        
        for n in nums:
            if n in val_set:
                return n
            val_set.add(n)
        return nums[-1]