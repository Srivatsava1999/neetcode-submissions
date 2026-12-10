class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        maxlen=0
        for num in numset:
            if (num-1) not in numset:
                currlen=1
                while (num+currlen) in  numset:
                    currlen+=1
                maxlen=max(maxlen,currlen)
        return maxlen