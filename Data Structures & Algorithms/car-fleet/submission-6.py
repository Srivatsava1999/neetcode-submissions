class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=[]
        count=[]
        for i in range(len(position)):
            pair.append((position[i],speed[i]))
        pair.sort(reverse=True)
        for p,s in pair:
            time=(target-p)/s
            count.append(time)
            if len(count)>=2 and count[-1]<=count[-2]:
                count.pop()
        return len(count)