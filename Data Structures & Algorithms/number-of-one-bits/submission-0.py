class Solution:
    def hammingWeight(self, n: int) -> int:
        sol = 0
        mask = 1
        for i in range(32):
            if n & mask != 0:
                sol = sol + 1
            mask = mask << 1
        return sol
