class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_s=[1]
        right_s=[1]
        prod=1
        l=len(nums)
        for i in range(0,l-1):
            prod*=nums[i]
            right_s.append(prod)
        prod=1
        for i in range(l-1,0,-1):
            prod*=nums[i]
            left_s.append(prod)
        for i in range(l):
            right_s[i]*=left_s[l-1-i]

        return(right_s)