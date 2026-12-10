class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        listsum=int(sum(nums))
        total=int((n*(n+1))/2)
        return int(total-listsum)