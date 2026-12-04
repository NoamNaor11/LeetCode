class Solution:
    def search(self, nums: list[int], target: int) -> int:
        right = len(nums) - 1
        left = 0
        middle = (left + right + 1) // 2
        # As long as the target may exist do:
        while left <= right:
            # If the target is larger than the middle, branch right and update vars.
            if target > nums[middle]:
                left = middle + 1
                middle = (left + right + 1) // 2
                continue
            # If the target is smaller than the middle, branch left and update vars.
            elif target < nums[middle]:
                right = middle - 1
                middle = (left + right + 1) // 2
                continue
            # Found the target
            elif target == nums[middle]:
                return middle
        # Didn't find target
        return -1