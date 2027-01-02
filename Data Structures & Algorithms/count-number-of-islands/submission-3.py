class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(r, c, visited):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return
            if (r,c) in visited:
                return
            visited.add((r,c))
            if grid[r][c] == '0':
                return
            dfs(r + 1, c, visited)
            dfs(r - 1, c, visited)
            dfs(r, c + 1, visited)
            dfs(r, c - 1, visited)

        visited = set()
        num_islands = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '0' or (r,c) in visited:
                    continue
                dfs(r,c,visited)
                num_islands += 1

        return num_islands