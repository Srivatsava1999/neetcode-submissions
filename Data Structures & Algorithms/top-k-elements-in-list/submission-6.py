class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map=defaultdict(int)
        sorted_count={}
        keys_list=[]
        result=[]
        for n in nums:
            count_map[n]=1+count_map.get(n,0)
            sorted_count=dict(sorted(count_map.items(), key=lambda item: item[1], reverse=True))
        keys_list=list(sorted_count.keys())
        for i in range(k):
            result.append(keys_list[i])
        return result
        # result=[key for key,count in count_map.items() if count>=k]
        # return result