class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        out = 0
        n = len(heights)
        left = [-1]*n
        right = [n]*n
        for i in range(n):
            if not stack:
                stack.append(i)
            else:
                h = heights[stack[-1]]
                while stack and heights[i]<=h:
                    stack.pop()
                    if stack:
                        h = heights[stack[-1]]
                if stack:
                    left[i] = stack[-1]
                else:
                    left[i]=-1
                stack.append(i)

        stack = []
                
        for i in range(n-1,-1,-1):
            if not stack:
                stack.append(i)
            else:
                h = heights[stack[-1]]
                while stack and heights[i]<=h:
                    stack.pop()
                    if stack:
                        h = heights[stack[-1]]
                if stack:
                    right[i] = stack[-1]
                else:
                    right[i] = n
                stack.append(i)

        for i in range(n):
            area = heights[i]*(right[i]-left[i]-1)
            out = max(area,out)
        
        return out
