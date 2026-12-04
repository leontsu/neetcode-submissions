class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        if n <= 2:
            return 1

        r = 0
        m = 1
        cur = 1

        for i in range(n - 2):
            r, m, cur = m, cur, r + m + cur

        return cur