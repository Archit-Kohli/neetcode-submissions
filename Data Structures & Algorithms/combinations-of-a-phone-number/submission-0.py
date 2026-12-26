class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        charmap = {
            "2":["a","b","c"],"3":["d","e","f"],
            "4":["g","h","i"],"5":["j","k","l"],"6":["m","n","o"],
            "7":["p","q","r","s"],"8":["t","u","v"],"9":["w","x","y","z"]
        }

        n = len(digits)
        if n==0:
            return []
        out = []
        subs = []
        def dfs(i):
            if i==n:
                s = "".join(subs)
                out.append(s)
                return
            for k in charmap[digits[i]]:
                subs.append(k)
                dfs(i+1)
                subs.pop()
            return
        dfs(0)
        return out