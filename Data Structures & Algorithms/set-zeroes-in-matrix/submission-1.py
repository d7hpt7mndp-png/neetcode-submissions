class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        rowZero = False
        # The work has two phases: first mark which rows and columns need wiping, then apply.

        # determine which rows/cols need to be Zero
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0 # wipe column c
                    if r > 0:
                        matrix[r][0] = 0 # wipe row r
                    else:
                        rowZero = True # wipe row 0
                        
        # apply to the inside
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0
        """
        The corner matrix[0][0] sits in both margins, so it can only hold one mark. It is used for column 0, and row 0 gets the separate variable rowZero.
        """
        if matrix[0][0] == 0:
            for r in range(ROWS):
                matrix[r][0] = 0

        if rowZero:
            for c in range(COLS):
                matrix[0][c] = 0


        