class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap=defaultdict(list)
        for word in strs:
            count=[0]*26
            for c in word:
                count[ord('z')-ord(c)]+=1
            hashmap[tuple(count)].append(word)
        return hashmap.values()

# from collections import defaultdict
# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         anagram_map=defaultdict(list)
#         # for s in strs:
#         #     sorted_s=tuple(sorted(s))
#         #     anagram_map[sorted_s].append(s)
        
#         # return anagram_map.values()

#         for s in strs:
#             count=[0]*26 # initializing to 0 for 26 times
#             for c in s:
#                 count[ord(c)-ord("a")]+=1
#             anagram_map[tuple(count)].append(s)
        
#         return anagram_map.values()