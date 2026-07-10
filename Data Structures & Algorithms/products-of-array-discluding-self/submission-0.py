class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product=1
        out=[]
        flag=0

        for _ in nums:
            if _ ==0:
                flag+=1
                continue
            product*=_
        
        if flag>1:
            return ([0 for _ in nums])

        if flag==1:
            for _ in nums:
                if _==0:
                    out.append(product)
                    continue
                out.append(0)
            return(out)

        for _ in nums:
            out.append(int(product/_))

        return(out)
