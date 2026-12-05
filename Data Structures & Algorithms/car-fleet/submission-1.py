class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        loc = []
        for i in range(n):
            loc.append((position[i],speed[i]))
        loc.sort()

        stack = []
        i = 0
        while i<n:
            if not stack:
                cur_pos,cur_spe = loc[i]
                cur_time = (target-cur_pos)/cur_spe
                stack.append(cur_time)
            else:
                time = stack[-1]

                cur_pos,cur_spe = loc[i]
                cur_time = (target-cur_pos)/cur_spe

                while stack and cur_time >= time: 
                    stack.pop()
                    if stack:
                        time = stack[-1]
                
                stack.append(cur_time)
            i+=1
        return len(stack)