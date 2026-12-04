class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maxArea = 0

        while l<r:
            width = r-l
            # height = min(heights[l], heights[r])
            area = width * min(heights[l], heights[r])

            if area > maxArea:
                maxArea = area

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
            
        return maxArea























    # def maxArea(self, heights: List[int]) -> int:
    #     l,r = 0, len(heights)-1
    #     area_max = 0
    #     while l < r:
    #         width = abs(l-r)
    #         h1 = heights[l]
    #         h2 = heights[r]
    #         height = min(h1,h2)
    #         area = height * width
            
    #         print(f"area: {area}, l:{l}, r:{r}")

    #         area_max = max(area, area_max)
            
    #         if heights[l] < heights[r]:
    #             l += 1
    #         else:
    #             r -= 1
        
    #     return area_max
