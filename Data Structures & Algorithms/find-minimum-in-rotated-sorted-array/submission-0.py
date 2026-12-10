class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r=0,len(nums)-1
        minchar=1001
        while l<=r:
            mid=(r+l)//2
            if nums[mid]<=nums[r]:
                minchar=min(minchar,nums[mid])
                r=mid-1
            elif nums[mid]>nums[r]:
                l=mid+1
        return minchar