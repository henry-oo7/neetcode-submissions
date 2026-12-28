class Solution:
    def trap(self, height: List[int]) -> int:
        output = 0
        left_high = height[0]
        maxima = [0] * len(height)
        maxima[-1] = height[-1]

        for i in range(len(height) - 2, -1, -1):
            maxima[i] = max(height[i], maxima[i + 1])

        for j in range(1,len(height) - 1):
            water = min(left_high, maxima[j]) - height[j]
            if water > 0:
                output += water
            if height[j] > left_high:
                left_high = height[j]
        return output

