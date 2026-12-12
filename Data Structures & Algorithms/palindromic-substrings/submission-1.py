class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = n
        for i in range(n):
            start,end = i,i
            while start>0 and end<n-1 and s[start-1]==s[end+1]:
                start-=1
                end+=1
                count+=1
            
            start,end = i,i+1
            if end<n and s[start]==s[end]:
                count+=1
                while start>0 and end<n-1 and s[start-1]==s[end+1]:
                    start-=1
                    end+=1
                    count+=1
        return count