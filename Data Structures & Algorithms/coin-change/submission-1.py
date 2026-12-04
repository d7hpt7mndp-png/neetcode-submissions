class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # every slot starting at amount + 1. That value works as infinity: the most coins any real answer could need is amount (all 1s), so amount + 1 means "not reachable yet." Any real answer will beat it in the min.
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            # Try each coin as the last one, skipping coins bigger than a.
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c]) # the 1 is coin c

        return dp[amount] if dp[amount] != amount + 1 else -1

        