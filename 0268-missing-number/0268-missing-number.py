class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        ret_val = n
        for i in range(n):
            ret_val ^= nums[i] ^ i
        return ret_val