from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # clear case of BFS
        # 1. identify the rotten fruit
        # 2. state check if queue is empty, check if the grid still contains healthy fruit, maybe just a counter instead of checking entire state at the end o(n)

        freshFruit = 0
        minutes = 0
        COLS = len(grid[0])
        ROWS = len(grid)
        USED = 4
        queue = deque()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    freshFruit += 1
                elif grid[row][col] == 2:
                    queue.append((row, col, 0))
        
        while queue:
            row, col, time = queue.popleft()
            minutes = time

            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            
            for dr, dc in directions:
                newRow = row + dr
                newCol = col + dc

                inbounds = (0 <= newRow < ROWS and 0 <= newCol < COLS)

                if not inbounds:
                    continue
                
                if grid[newRow][newCol] != 1:
                    continue
                
                grid[newRow][newCol] = USED
                freshFruit -= 1
                queue.append((newRow, newCol, minutes + 1))
            
        if freshFruit != 0:
            return -1
        else:
            return minutes
