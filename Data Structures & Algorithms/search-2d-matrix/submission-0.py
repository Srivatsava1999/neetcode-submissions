class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lm,ln,rm,rn=0,0,len(matrix)-1,len(matrix[0])-1
        
        while lm<=rm:
            midm=lm+(rm-lm)//2
            # print(matrix[midm][rn])
            if matrix[midm][rn]>target:
                if matrix[midm][ln]<target:
                    while ln<=rn:
                        midn=ln+(rn-ln)//2
                        # print(matrix[midm][midn])
                        if matrix[midm][midn]>target:
                            rn=midn-1
                        elif matrix[midm][midn]<target:
                            ln=midn+1
                        else:
                            return True
                elif matrix[midm][ln]>target:
                    rm=midm-1
                else:
                    return True
            elif matrix[midm][rn]<target:
                lm=midm+1
            else:
                return True                
        return False