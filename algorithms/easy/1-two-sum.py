"""
1. Two Sum
Easy
https://leetcode.com/problems/two-sum/

Solution: HashMap for O(n) lookup instead of looping through the whole list
"""
class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
