class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        visited = set()
        R, C = len(grid), len(grid[0])
        q = deque()

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 0:
                    visited.add((r,c))
                    q.append((r,c))

        def discover(r,c):
            if (r not in range(R) or
                c not in range(C) or
                (r,c) in visited or
                grid[r][c] == -1):
                visited.add((r,c))
                return

            visited.add((r,c))
            q.append((r,c))

        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                discover(r + 1, c)
                discover(r - 1, c)
                discover(r, c + 1)
                discover(r, c - 1)
            dist += 1