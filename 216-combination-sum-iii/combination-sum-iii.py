class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []

        def dfs(start: int, rem_k: int, rem_n: int, path: list[int]) -> None:
            if rem_k == 0 and rem_n == 0:
                res.append(path.copy())
                return
            if rem_k == 0 or rem_n < 0:
                return

            for num in range(start, 10):
                if num > rem_n:
                    break
                path.append(num)
                dfs(num + 1, rem_k - 1, rem_n - num, path)
                path.pop()

        dfs(1, k, n, [])
        return res