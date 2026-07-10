class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic={}
        for _ in nums:
            if _ in dic:
                return True
            else:
                dic[_]=1
        return False