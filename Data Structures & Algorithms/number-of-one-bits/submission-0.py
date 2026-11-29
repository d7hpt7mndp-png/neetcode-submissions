class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            n &= (n-1)
            res += 1
        return res


        """res = 0 # total number of 1
        while n:
            res += n % 2
            n = n >> 1 # >> is the right shift operator: n >> 1 slides every bit of n one position to the right.
        return res"""