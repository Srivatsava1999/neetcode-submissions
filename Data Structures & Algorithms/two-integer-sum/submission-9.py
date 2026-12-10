class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map={}
        for i,v in enumerate(nums):
            num_map[v]=i
        for i,v in enumerate(nums):
            diff=target-v
            if diff in nums and num_map[diff]!=i:
                return[i,num_map[diff]]
            else:
                continue
         