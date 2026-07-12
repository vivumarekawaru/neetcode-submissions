class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_=0
        cur=set()
        try:
            last=min(nums)
        except:
            return(0)
        nums=set(nums)
        while True:
            cur.add(min(nums))
            if last+1 in nums:
                cur.add(last+1)
                last+=1
            else:
                nums=nums-cur
                if len(nums)==0:
                    break
                last=min(nums)
                if max_<len(cur):
                    max_=len(cur)
                cur.clear()
        return (max(max_,len(cur)))


