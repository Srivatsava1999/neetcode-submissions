class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result=[0]*len(nums)
        for i in range(len(nums)):
            n=0
            product=1
            while n<len(nums):
                if n==i:
                    n+=1
                    continue
                product*=nums[n]
                n+=1
            print(product)
            result[i]=product
        return result