class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=[]
        fleet_count=[]
        for i in range(len(position)):
            pair.append((position[i],speed[i]))  
        pair.sort(reverse=True)
        for p,s in pair:
            time=(target-p)/s
            fleet_count.append(time)
            if len(fleet_count)>=2 and fleet_count[-1]<=fleet_count[-2]:
                fleet_count.pop()
        return len(fleet_count)