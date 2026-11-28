class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # goal: see if a given coordinate can reach both atlantic and pacific.
        # seems like a multi-source DFS here again where we use the borders to see what is reachable.
        # once we run multi-source DFS, we can see all the values that are reachable by either the Pacific or Atlantic.
        # what do we need?, we would need to store these places that are reachable by either.
        # we would then need to see if it exists in such a set

        COLS = len(heights[0])
        ROWS = len(heights)
        
        Pvisited = set()
        Avisited = set()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        def inbounds(row, col):
            return (0 <= row < ROWS and 0 <= col < COLS)

        def dfs(row, col, visited):
            if not inbounds(row, col) or ((row, col) in visited):
                return

            visited.add((row, col))

            for dr, dc in directions:
                newRow = dr + row
                newCol = dc + col

                if inbounds(newRow, newCol) and heights[newRow][newCol] >= heights[row][col]:
                    dfs(newRow, newCol, visited)
            return
            
        
        # build pacific
        for row in range(ROWS):
            dfs(row, 0, Pvisited)
            for col in range(COLS):
                dfs(0, col, Pvisited)

        # build atlantic
        for row in range(ROWS):
            dfs(row, COLS - 1, Avisited)
            for col in range(COLS):
                dfs(ROWS - 1, col, Avisited)

        common = Avisited & Pvisited

        return list(common)

