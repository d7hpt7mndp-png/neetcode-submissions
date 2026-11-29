class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0

        def bfs(r, c):
            # BFS uses a queue: first in, first out, like a line at a counter.
            q = collections.deque()
            # This marks the starting cell as seen and puts it in the queue. The queue holds cells whose neighbors still need checking.
            visit.add((r,c))
            q.append((r,c))

            while q:
                # While cells are waiting, take the oldest one.
                row, col = q.popleft()
                # The four offsets are down, up, right, and left.
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                #Adding one to the current cell gives a neighbor’s coordinates.
                for dr, dc in directions:
                    r, c = row+dr, col+dc
                    if (r in range(rows) and # row is on the grid, same as 0 <= r < rows
                        c in range(cols) and # column is on the grid
                        grid[r][c] == '1' and # it is land (the grid holds strings, not integers)
                        (r, c) not in visit): # it hasn’t been claimed yet

                        # The neighbor is part of this island, so it is queued for its own neighbors to be checked, and marked right away. Marking at the moment of queuing, not later when it is popped, stops the same cell from being queued twice.
                        q.append((r, c))
                        visit.add((r, c))
                        # When the queue empties, every cell connected to the start has been visited.

        for r in range(rows):
            for c in range(cols):
                # The scan visits every cell. Unvisited land must belong to a new island, so the code floods it and adds one to the count. Land that is already in visit belongs to an island counted earlier and is skipped.
                if grid[r][c] == '1' and (r, c) not in visit:
                    bfs(r, c)
                    islands += 1
        return islands