"""
LeetCode 26. Remove Duplicates from Sorted Array (Easy)
https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Day 4 - Two Pointers (same direction: read/write) - 2026-12-15

Idea: nums[0] is always kept, so start both pointers at 1. `read` visits
every element; `write` is the next slot to fill. Because the array is
sorted, duplicates sit next to each other, so a value is new if it differs
from the last unique value written (nums[write - 1]). Copy new values into
nums[write] and move write forward. Return write = k (count of uniques).

Key insight: we don't "push duplicates back" - only the first k slots are
checked, so we simply OVERWRITE (nums[write] = nums[read]) instead of
swapping like in Move Zeroes. Whatever is after index k is junk.

Time:  O(n)
Space: O(1)   - in place
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 1
        read = 1

        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1
        return write  # outside the loop - return only after every element is read


if __name__ == "__main__":
    for arr in ([1, 1, 2], [0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [1, 1, 2, 2, 3]):
        k = Solution().removeDuplicates(arr)
        print(k, arr[:k])  # 2 [1, 2] / 5 [0, 1, 2, 3, 4] / 3 [1, 2, 3]
