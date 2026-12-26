class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        """
        left_arr = [1] * n
        for i in range(1, n, 1):
            left_arr[i] = left_arr[i-1] * nums[i-1]
        right_arr = [1] * n
        for i in range(n - 2, -1, -1):
            right_arr[i] = right_arr[i+1] * nums[i+1]
        final_arr = [1] * n
        for i in range(n):
            final_arr[i] = left_arr[i] * right_arr[i]
        return final_arr
        """
        final_arr = [1] * n
        x = 1
        for i in range(1, n, 1):
            final_arr[i] = final_arr[i-1] * nums[i-1]
        for i in range(n - 1, -1, -1):
            final_arr[i] *= x
            x *= nums[i]
        return final_arr