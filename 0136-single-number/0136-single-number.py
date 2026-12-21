class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        return_val = 0
        # XOR is associative
        for i in range(len(nums)):
            return_val = return_val ^ nums[i]
        return return_val