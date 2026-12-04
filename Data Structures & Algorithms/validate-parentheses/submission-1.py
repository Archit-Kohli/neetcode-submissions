class Solution:
    def isValid(self, s: str) -> bool:
        hmap = {')':'(','}':'{',']':'['}
        stack = []
        for i in range(len(s)):
            char = s[i]
            if char in hmap:
                if not stack or stack[-1]!=hmap[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return True if not stack else False