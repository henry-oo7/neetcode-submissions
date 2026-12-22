class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0
        l,r = 0, len(heights) - 1
        while l < r:
            width = r - l
            height = min(heights[l],heights[r])
            curr_area = height * width
            if curr_area > max:
                max = curr_area
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max 