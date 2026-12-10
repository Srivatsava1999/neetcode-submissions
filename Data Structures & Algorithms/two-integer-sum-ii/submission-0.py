class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        diff=0
        for i in range(len(numbers)):
            pointer=len(numbers)-1
            diff=target-numbers[i]
            while i<pointer:
                if numbers[pointer]== diff:
                    return [i+1,pointer+1]
                else:
                    pointer-=1
        


        