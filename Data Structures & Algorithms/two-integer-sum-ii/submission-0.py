class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p_s=0
        p_e=len(numbers)-1
        while p_s<p_e:
            val=numbers[p_s]+numbers[p_e]
            if val==target:
                return [p_s+1,p_e+1]
            if val>target:
                p_e-=1
            else:
                p_s+=1
        return (-1)