class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = 0
        resLen = 1
        n = len(s)
        for i in range(n):
            start,end = i,i
            while start>0 and end<n-1 and s[start-1]==s[end+1]:
                start-=1
                end+=1
                if end-start+1>resLen:
                    res = start
                    resLen = end-start+1
            start,end = i,i+1
            if end<n and s[start]==s[end]:
                if end-start+1>resLen:
                        res = start
                        resLen = end-start+1
                while start>0 and end<n-1 and s[start-1]==s[end+1]:
                    start-=1
                    end+=1
                    if end-start+1>resLen:
                        res = start
                        resLen = end-start+1
        return s[res:res+resLen]