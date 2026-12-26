class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m,n = len(board), len(board[0])
        seen = set()
        def dfs(x,y,i):
            nonlocal cur, seen
            if cur==word:
                return True
            if len(seen)==m*n:
                return False
            moves = [(1,0),(-1,0),(0,1),(0,-1)]
            for dx,dy in moves:
                if i+1<len(word) and 0<=x+dx<m and 0<=y+dy<n and (x+dx,y+dy) not in seen and board[x+dx][y+dy]==word[i+1]:
                    cur+=board[x+dx][y+dy] 
                    seen.add((x+dx,y+dy))
                    out = dfs(x+dx,y+dy,i+1)
                    seen.remove((x+dx,y+dy))
                    cur=cur[:-1]
                    if out:
                        return True
            return False
        
        for i in range(m):
            for j in range(n):
                out = False
                cur = board[i][j]
                seen = set([(i,j)])
                if cur==word[0]:
                    out = dfs(i,j,0)
                seen = set()
                cur = ""
                if out:
                    return True
        return False
        