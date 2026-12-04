class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Initialzing helper variables
        curr_x = float('inf')
        curr_y = 0
        curr_sum = 0
        # Going over the array only one time
        for i in range(len(prices)):
            # Got a new buying point
            if curr_x >= prices[i]:
                curr_x = prices[i]
                curr_y = prices[i]
            # Got a better sale point
            if curr_y <= prices[i]:
                curr_y = prices[i]
            # Updating the sum, if needed
            if curr_sum < curr_y - curr_x:
                curr_sum = curr_y - curr_x
        return curr_sum
            

        