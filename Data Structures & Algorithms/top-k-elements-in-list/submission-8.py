class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map={}
        result=[]
        for n in nums:
            if n in count_map:
                count_map[n]=count_map[n]+1
            else:
                count_map[n]=1
        for i in range(k):
            freq=max(count_map, key=count_map.get)
            result.append(freq)
            del count_map[freq]
        return result


