from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # 3 states per coordinate [land, treasure, water]
        # find distance from all [land : treasure OR treasure : land]
        # remain INF, if not reachable.
        # must be in place

        # must be BFS from treasure chest to all land cells, mark it with a distance != 2147483647, then we will run a minimum check on from every other treasure chest.


        cols = len(grid[0])
        rows = len(grid)
        queue = deque()
        LAND = 2147483647

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0: # TREASURE
                    queue.append((row, col))
        
        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        while queue:
            row, col = queue.popleft()
            for dr, dc in directions:
                newRow = row + dr
                newCol = col + dc

                inbounds = ( 0 <= newRow < rows and 0 <= newCol < cols)

                if not inbounds:
                    continue

                if grid[newRow][newCol] != LAND: continue
                grid[newRow][newCol] = grid[row][col] + 1

                queue.append((newRow, newCol))

                

        

        
