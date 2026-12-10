class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if len(heights)==2:
            return min(heights[0],heights[1])
        l,r=0,len(heights)-1
        max_volume=1
        while l<r:
            pos_diff=r-l
            volume=pos_diff*min(heights[l],heights[r])
            max_volume=max(volume,max_volume)
            if heights[r]>heights[l]:
                l+=1
            else:
                r-=1
        return max_volume
        
        