class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums)==1:
            return [nums[0]]
        countMap={}
        for i in range(len(nums)):
            countMap[nums[i]]=1+countMap.get(nums[i],0)
        freq=[[]for i in range(len(nums)+1)]
        for num, cnt in countMap.items():
            freq[cnt].append(num)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                res.append(num)
                if len(res)==k:
                    return res