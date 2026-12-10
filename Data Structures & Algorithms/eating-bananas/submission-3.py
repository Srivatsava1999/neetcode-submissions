class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if ((h//len(piles))+(h%len(piles)>0))==1:
            return max(piles)
        l,r=1,max(piles)
        minrate=r
        while l<=r:
            k=(r+l)//2
            totaltime=0
            for p in piles:
                totaltime+=math.ceil(float(p)/k)
            if totaltime<=h:
                r=k-1
                minrate=k
            else:
                l=k+1
        return minrate



        
        