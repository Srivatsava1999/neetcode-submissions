class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maxcap=0
        while l<r and r<len(heights):
            spaces=r-l
            minbar=min(heights[l],heights[r])
            tempcap=spaces*minbar
            maxcap=max(maxcap,tempcap)
            if heights[l]<=heights[r]:
                l+=1
            else:
                r-=1
        return maxcap
            
        
        