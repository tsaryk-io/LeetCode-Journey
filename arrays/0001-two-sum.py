"""
LeetCode 1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/
Day 1 - Arrays & Hashing - 2026-12-12

Idea: walk through nums once. For each number, compute the partner
needed to reach target (target - num). Keep a dictionary of numbers
already seen (value -> index) so checking for the partner is O(1).
Check BEFORE adding the current number, so an element never pairs
with itself.

Time:  O(n)   - one pass, O(1) average dictionary lookups
Space: O(n)   - the dictionary can hold up to n entries

First attempt (brute force, O(n^2)): for each index i, loop over the
indices seen before it and check whether nums[j] == target - nums[i].
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # value -> index

        for i in range(len(nums)):
            needed = target - nums[i]

            if needed in seen:
                return [seen[needed], i]

            seen[nums[i]] = i

        return []  # problem guarantees a solution; kept for safety


if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))  # [0, 1]
    print(s.twoSum([3, 2, 4], 6))       # [1, 2]
    print(s.twoSum([3, 3], 6))          # [0, 1]
