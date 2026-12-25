class Solution(object):
    def largestRectangleArea(self, heights):
        stack = [-1]
        max_area = 0
        for i, h in enumerate(heights):
            while stack[-1] != -1 and heights[stack[-1]] >= h:
                height = heights[stack.pop()]
                max_area = max(max_area, height * (i - stack[-1] - 1))
            stack.append(i)
        n = len(heights)
        while stack[-1] != -1:
            height = heights[stack.pop()]
            max_area = max(max_area, height * (n - stack[-1] - 1))
        return max_area