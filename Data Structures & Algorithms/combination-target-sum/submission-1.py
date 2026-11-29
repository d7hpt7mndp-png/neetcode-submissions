class Solution:
    """
    At each index i the code makes a binary decision: take nums[i] (and stay at i, so it can be taken again), or skip nums[i] for good and move to i + 1.
    """
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy()) # success: save a snapshot
                """
                The .copy() matters because cur is a single list that every call mutates. Without the copy, res would hold several references to that one list, which is empty by the end.
                """
                return
            if i >= len(nums) or total > target:
                return  # dead end: out of numbers, or overshot

            cur.append(nums[i]) # choose: take nums[i], cur grows by nums[i]
            dfs(i, cur, total + nums[i]) # explore, staying at i so it can be reused
            cur.pop() # clean it before we go down to other decision
            dfs(i + 1, cur, total) # other branch: skip nums[i] and never return to it

        dfs(0, [], 0)

        return res