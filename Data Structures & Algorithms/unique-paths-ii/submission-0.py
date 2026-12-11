class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        M, N = len(obstacleGrid), len(obstacleGrid[0])
        dp = [0] * N
        dp[N - 1] = 1

        for m in reversed(range(M)):
            for n in reversed(range(N)):
                if obstacleGrid[m][n]:
                    dp[n] = 0
                elif n + 1 < N:
                    dp[n] = dp[n] + dp[n + 1]

        return dp[0]