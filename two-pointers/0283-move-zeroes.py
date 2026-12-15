"""
LeetCode 283. Move Zeroes (Easy)
https://leetcode.com/problems/move-zeroes/
Day 3 - Two Pointers (same direction: read/write) - 2026-12-14

Idea: `read` visits every element; `write` marks where the next non-zero
should go. When read finds a non-zero, swap it into the write slot and
move write forward. Everything before write is non-zero (original order);
everything from write up to read is zero.

Why not opposite-end pointers? Swapping a left zero with a right number
breaks the order of the non-zeros: [0,1,0,3,12] -> [12,1,0,3,0].

Not bubble sort (that swaps neighbors over many passes, O(n^2)); this is
one pass, like the partition step of quicksort with the condition "!= 0".

Time:  O(n)
Space: O(1)   - in place
"""

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] == 0:
                continue
            else:
                nums[read], nums[write] = nums[write], nums[read]
                write += 1

        # Shorter equivalent:
        # if nums[read] != 0:
        #     nums[read], nums[write] = nums[write], nums[read]
        #     write += 1


if __name__ == "__main__":
    for arr in ([0, 1, 0, 3, 12], [0]):
        Solution().moveZeroes(arr)
        print(arr)  # [1, 3, 12, 0, 0] / [0]
