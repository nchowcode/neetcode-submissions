from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        LAND = 2147483647
        cols = len(grid[0])
        rows = len(grid)

        queue = deque()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    queue.append((row, col))
                
        while queue:
            row, col = queue.popleft()

            directions = [(-1, 0), (1,0), (0,1),(0,-1)]
            for dr, dc in directions:
                nextRow = row + dr
                nextCol = col + dc

                inbounds = (0 <= nextCol < cols and 0 <= nextRow < rows)

                if not inbounds:
                    continue
                
                if grid[nextRow][nextCol] != LAND:
                    continue
                
                # at this point, filtered to only valid LAND + directions

                grid[nextRow][nextCol] = grid[row][col] + 1
                queue.append((nextRow, nextCol))