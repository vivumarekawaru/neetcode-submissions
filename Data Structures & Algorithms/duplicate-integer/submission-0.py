class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lis=[]
        for _ in nums:
            if _ in lis:
                return True
            else:
                lis.append(_)
        return False