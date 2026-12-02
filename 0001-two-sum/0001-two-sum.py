class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        1) O(nlogn) time
        
        n = len(nums)
        tuple_arr = [(nums[i], i) for i in range(n)]
        tuple_arr.sort()

        i = 0
        j = n - 1

        while i < j:
            if tuple_arr[i][0] + tuple_arr[j][0] == target:
                return [tuple_arr[i][1], tuple_arr[j][1]]
            elif tuple_arr[i][0] + tuple_arr[j][0] < target:
                i += 1
            else:
                j -= 1
        return []
        """
        """
        2)
        I'll create a dict of: key = value from the list, value = idx.
        dict is {number_val : index, ... }
        Now go over each number in nums, calculate target - number, and search it in dict_a
        in O(1) time and return the indexes. if not found, save the component.
        If we finished the loop, return false.
        """

        dict_a = {}
        for i in range(len(nums)):
            if target - nums[i] in dict_a:
                return [dict_a[target - nums[i]], i]
            dict_a[nums[i]] = i
        return []
        