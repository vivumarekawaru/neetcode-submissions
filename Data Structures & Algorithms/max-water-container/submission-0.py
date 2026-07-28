class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_=0
        for i,h in enumerate(heights):
            p_e=len(heights)-1
            check=heights[-1]
            while check<h:
                p_e-=1
                check=heights[p_e]
            max_=max((p_e-i)*h,max_)
        heights.reverse()
        max_2=0
        for i,h in enumerate(heights):
            p_e=len(heights)-1
            check=heights[-1]
            while check<h:
                p_e-=1
                check=heights[p_e]
            max_2=max((p_e-i)*h,max_2,max_)
        return (max_2)

