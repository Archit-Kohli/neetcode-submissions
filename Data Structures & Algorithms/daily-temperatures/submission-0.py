class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [1,4,1,2,1,0,0]
        out = [0]*len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            temp = temperatures[i]
            if not stack:
                stack.append((temp,i))
                out[i] = 0
            else:
                while stack and stack[-1][0]<temp:
                    t,idx = stack.pop()
                    if out[idx] == 0:
                        out[idx] = i-idx
                stack.append((temp,i))
        return out