class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        res = 0
        R, C = len(grid), len(grid[0])

        visited = set()

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            visited.add((r, c))

            while q:
                r, c = q.popleft()

                for nr, nc in [(r + 1, c),
                               (r - 1, c),
                               (r, c + 1),
                               (r, c - 1)]:

                    if (nr not in range(R) or
                        nc not in range(C) or
                        (nr, nc) in visited or
                        grid[nr][nc] == "0"):
                        continue

                    q.append((nr, nc))
                    visited.add((nr, nc))

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    res += 1

        return res