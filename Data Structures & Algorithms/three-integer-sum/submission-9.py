class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums=sorted(nums)
        out=[]
        
        for i,x in enumerate(sorted_nums):
            if i>0 and x==sorted_nums[i-1]:
                continue
            p_s=i+1
            p_e=len(nums)-1
            tar=-x
            while p_s<p_e:
                if sorted_nums[p_s]+sorted_nums[p_e]==tar:
                    out.append([x,sorted_nums[p_s],sorted_nums[p_e]])
                elif sorted_nums[p_s]+sorted_nums[p_e]>tar:
                    p_e-=1
                    continue
                else:
                    p_s+=1
                    continue
                while p_s<p_e and sorted_nums[p_s]==sorted_nums[p_s+1]:
                    p_s+=1
                while p_s<p_e and sorted_nums[p_e]==sorted_nums[p_e-1]:
                    p_e-=1
                p_s+=1
                p_e-=1
    
        return(out)
                


