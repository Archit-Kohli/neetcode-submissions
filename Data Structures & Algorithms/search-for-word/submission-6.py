class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        seen = set()

        def dfs(r: int, c: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if (
                r < 0 or r >= m or c < 0 or c >= n
                or (r, c) in seen
                or board[r][c] != word[idx]
            ):
                return False

            seen.add((r, c))
            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )
            seen.remove((r, c))
            return found

        return any(
            dfs(r, c, 0)
            for r in range(m)
            for c in range(n)
            if board[r][c] == word[0]
        )