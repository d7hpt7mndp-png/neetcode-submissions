class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)] # one extra for the extra 0 column and rows
        
        # start at bottom right of the matrix
        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):
                if text1[i] == text2[j]: # if they matches
                    dp[i][j] = 1 + dp[i + 1][j + 1] # go diagonally
                else: # if they don't match, go right or down
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])

        return dp[0][0]