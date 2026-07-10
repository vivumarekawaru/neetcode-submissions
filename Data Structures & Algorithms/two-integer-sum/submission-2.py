class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i,x in enumerate(nums):
            y=target-x
            if y!=x:
                for n,p_y in enumerate(nums):
                    if p_y==y:
                        return [i,n]
            else: 
                flag=0
                for n,p_y in enumerate(nums):
                    if p_y==y and flag==0:
                        flag=1
                        continue
                    if p_y==y:
                        return [i,n]
                
