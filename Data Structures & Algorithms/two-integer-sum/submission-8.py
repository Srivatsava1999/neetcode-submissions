class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i,v in enumerate(nums):
            diff=target-v
            if (diff in nums[i+1:]):
                return [i,nums[i+1:].index(diff)+(i+1)]
            else:
                continue
        return
                