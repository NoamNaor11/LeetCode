class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        max_count = 0
        count = 0
        for i in range(len(nums)):
            curr = nums[i]
            if (curr - 1) not in  nums_set:
                while curr in nums_set:
                    count += 1
                    nums_set.remove(curr)
                    curr += 1
                max_count = max(max_count, count)
                count = 0
        return max_count
