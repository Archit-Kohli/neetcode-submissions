class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        loc = []
        for i in range(n):
            loc.append((position[i],speed[i]))
        loc.sort()

        # print(loc)

        stack = []
        i = 0
        while i<n:
            if not stack:
                stack.append(loc[i])
            else:
                pos,spe = stack[-1]
                time = (target-pos)/spe

                cur_pos,cur_spe = loc[i]
                cur_time = (target-cur_pos)/cur_spe

                while stack and cur_time >= time: 
                    stack.pop()
                    if stack:
                        pos,spe = stack[-1]
                        time = (target-pos)/spe
                
                stack.append(loc[i])
            i+=1
        return len(stack)