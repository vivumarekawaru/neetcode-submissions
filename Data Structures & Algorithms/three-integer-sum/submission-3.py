class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums=sorted(nums)
        judge=set(nums)
        out=[]
        for i,x in enumerate(sorted_nums):
            if i>0 and x==sorted_nums[i-1]:
                continue
            for j,n in enumerate(sorted_nums):
                if j<=i:
                    continue
                if j!=i+1 and n==sorted_nums[j-1]:
                    continue
                sumed=x+n
                if -sumed in judge:
                    for k,m in enumerate(sorted_nums):
                        if k<=j:
                            continue
                        if m+sumed==0:
                            out.append([x,n,m])
                            break
        return(out)
                


