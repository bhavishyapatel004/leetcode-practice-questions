from collections import deque

class Solution:
    def bfs(self, i, j, visited, grid):
        rows = len(grid)
        cols = len(grid[0])

        queue = deque()
        queue.append((i, j))
        visited[i][j] = 1

        while queue:
            x, y = queue.popleft()

            for xx, yy in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                newi = x + xx
                newj = y + yy

                if newi < 0 or newj < 0 or newi >= rows or newj >= cols:
                    continue

                if grid[newi][newj] == "0":
                    continue

                if visited[newi][newj] == 1:
                    continue

                visited[newi][newj] = 1
                queue.append((newi, newj))

    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])

        visited = [[0 for _ in range(cols)] for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and visited[r][c] == 0:
                    count += 1
                    self.bfs(r, c, visited, grid)

        return count