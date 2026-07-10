class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i,n in enumerate(nums):
            y=target-n
            if y in dic:
                return [dic[y],i]
            dic[n]=i