class Solution:
    def isValid(self, s: str) -> bool:
        hmap = {')':'(','}':'{',']':'['}
        stack = []
        for i in range(len(s)):
            char = s[i]
            if not stack:
                if char in hmap:
                    return False
                stack.append(char)
            else:
                if char in hmap:
                    if stack[-1]!=hmap[char]:
                        return False
                    stack.pop()
                else:
                    stack.append(char)
        return True if not stack else False