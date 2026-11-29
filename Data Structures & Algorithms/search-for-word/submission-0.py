class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set() # This holds the cells the current path is standing on, stored as (r, c) tuples.

        def dfs(r, c, i): # i is the index of the letter in word that this cell must match.
            if i == len(word):
                return True
            if (r < 0 or c < 0
                    or r >= ROWS or c >= COLS
                    or word[i] != board[r][c] # this cell holds the wrong letter
                    or (r, c) in path): # this cell is already used earlier in the path
                return False

            path.add((r, c)) # Adding it to path stops later steps from reusing it.
            """
            Each call asks whether the rest of the word, from letter i + 1, can be spelled starting at that neighbor. res is True if any direction works. or stops at the first True, so the remaining directions are skipped.
            """
            res = (dfs(r + 1, c, i + 1) or  # down
                dfs(r - 1, c, i + 1) or     # up
                dfs(r, c + 1, i + 1) or     # right
                dfs(r, c - 1, i + 1))       # left
            path.remove((r, c))
            return res

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        return False