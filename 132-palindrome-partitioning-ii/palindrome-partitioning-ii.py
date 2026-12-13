class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return 0

        # is_pal[i][j] -> True if s[i..j] is a palindrome
        is_pal = [[False] * n for _ in range(n)]

        # Fill shorter lengths first so inner substrings [i+1][j-1] are ready
        for length in range(1, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j] and (length <= 2 or is_pal[i + 1][j - 1]):
                    is_pal[i][j] = True

        # cuts[i] -> minimum cuts needed for prefix s[0..i]
        cuts = [0] * n
        for i in range(n):
            if is_pal[0][i]:
                cuts[i] = 0
            else:
                cuts[i] = i
                for j in range(1, i + 1):
                    if is_pal[j][i]:
                        cuts[i] = min(cuts[i], cuts[j - 1] + 1)

        return cuts[n - 1]