class Solution:
    def climbStairs(self, n: int) -> int:
        v1 = 1
        v2 = 2
        v = 3
        if n < 3:
            return n
        
        for i in range(3, n + 1):
            v = v1 + v2
            v1 = v2
            v2 = v

        return v