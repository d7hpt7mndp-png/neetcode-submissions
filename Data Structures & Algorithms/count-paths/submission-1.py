class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n # bottom row

        for i in range(m - 1): # go through all other rows
            newRow = [1] * n # value at the right
            for j in range(n - 2, -1, -1): #skip the rightmost column as it's 1
                newRow[j] = newRow[j + 1] + row[j] #right plus down
            row = newRow # update the old row for next iteration
        return row[0]