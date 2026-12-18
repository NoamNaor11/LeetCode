class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        if cost == None:
            return 0
        if len(cost) == 1:
            return cost[0]
        v0 = cost[0]
        v1 = cost[1]
        
        for i in range(2, len(cost)):
            v = min(v0 , v1) + cost[i]
            v0 = v1
            v1 = v

        return min(v0, v1)
