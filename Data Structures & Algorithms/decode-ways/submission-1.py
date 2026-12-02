class Solution:
    def numDecodings(self, s: str) -> int:
        dp = { len(s) : 1} # base case end of string = 1

        def dfs(i): # i is our position in s
            if i in dp: # already been catched or i end of string
                return dp[i]
            if s[i] == "0":
                return 0

            res = dfs(i + 1)
            """
            Standing at position i, the next letter uses either one digit or two digits. 
            So the number of ways from i is the sum of those two choices
            """
            # Two digits: allowed only if there are two digits left and they form a number from 10 to 26:
            if (i + 1 < len(s) and (s[i] == "1" or 
            s[i] == "2" and s[i + 1] in "0123456")):
            # If so, add the ways to decode what's left after those two digits.
                res += dfs(i + 2)
            # Store the answer so i is never computed twice.
            dp[i] = res
            return res
        return dfs(0)


