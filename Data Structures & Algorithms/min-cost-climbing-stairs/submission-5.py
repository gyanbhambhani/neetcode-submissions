class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one, two = cost[0], cost[1]
        for i in range(2, len(cost)):
            curr = cost[i] + min(one, two)
            one, two = two, curr
        return min(one, two)
