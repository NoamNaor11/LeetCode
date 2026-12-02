class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        
        1) O(nlogn) time

        nums.sort()
        for i in range(len(nums) - 1):
            if (nums[i] == nums[i + 1]):
                return True
        return False
        """
        """

        2) O(n) time

        """
        helper_set = set()
        for i in range(len(nums)):
            if (nums[i] not in helper_set):
                helper_set.add(nums[i])
            else:
                return True
        return False