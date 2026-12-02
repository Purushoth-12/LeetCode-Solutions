class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        path = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                res.append(path.copy())
                return

            needed = k - len(path)
            max_start = n - needed + 1

            for i in range(start, max_start + 1):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return res