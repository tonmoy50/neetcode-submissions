class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        lptr, rptr = 0, len(heights) -1

        while lptr < rptr:
            area = max(area, (rptr - lptr) * min(heights[lptr], heights[rptr]))
            if heights[lptr] < heights[rptr]:
                lptr += 1
            else:
                rptr -= 1
        
        return area
