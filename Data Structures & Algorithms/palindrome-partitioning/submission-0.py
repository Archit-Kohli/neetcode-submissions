class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(l,r):
            while l<r:
                if s[l]!=s[r]:
                    return False
                l+=1
                r-=1
            return True
        
        out = []
        n = len(s)
        subs = []
        def dfs(j,i):
            if i>=n:
                if j==i:
                    out.append(subs.copy())
                return
            if isPalindrome(j,i):
                subs.append(s[j:i+1])
                dfs(i+1,i+1)
                subs.pop()

            dfs(j,i+1)
            return 
        
        dfs(0,0)
        return out