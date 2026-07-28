class Solution:
    def maxArea(self, heights: List[int]) -> int:
        out=0
        for i,h in enumerate(heights):
            p_e=len(heights)-1
            check=heights[-1]
            max_=0
            while check<h:
                max_=max((p_e-i)*check,max_)
                p_e-=1
                check=heights[p_e]
            out=max(max_,h*(p_e-i),out)
        return(out)

                
        

