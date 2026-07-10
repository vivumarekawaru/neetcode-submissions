class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i,x in enumerate(nums):
            if x in dic:
                dic[x].append(i)
            else:
                dic[x]=[i]

        for x in nums:
            y=target-x
            if y==x:
                if len(dic[x])>1:
                    return [dic[x][0],dic[x][1]]
                continue
            if y in dic:
                return [dic[x][0],dic[y][0]]
        
        
        