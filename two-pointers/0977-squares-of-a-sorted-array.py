"""
LeetCode 977. Squares of a Sorted Array (Easy)
https://leetcode.com/problems/squares-of-a-sorted-array/
Day 4 - Two Pointers (opposite ends) - 2026-12-15

Approach 1 (SolutionSort): square every value, then sort.
    Time O(n log n), Space O(n).
    Gotcha: square the VALUE nums[i], not the index i.

Approach 2 (Solution): two pointers from the ends, fill result from the back.
    A square measures distance from 0, and in a sorted array the numbers
    farthest from 0 are always at the two ends - so the biggest remaining
    square is always at `left` or `right`, never in the middle.
    Compare the two end squares, place the bigger one at result[pos],
    move ONLY that pointer inward, then pos -= 1.
    `while left <= right` (not <) so the last element is placed too.
    Similar to the merge step of merge sort.
    Time O(n), Space O(n) for the result.
"""


class SolutionSort:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        nums_squared = []
        for i in range(len(nums)):
            i_sq = pow(nums[i], 2)
            nums_squared.append(i_sq)
        nums_squared.sort()
        return nums_squared


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = [0] * len(nums)                # placeholders, filled from the back
        left, right = 0, len(nums) - 1          # two pointers at the ends
        pos = len(nums) - 1                     # next slot to fill in result

        while left <= right:
            left_sq = nums[left] ** 2
            right_sq = nums[right] ** 2

            if left_sq > right_sq:
                result[pos] = left_sq
                left += 1                       # used left -> move left inward
            else:
                result[pos] = right_sq
                right -= 1                      # used right -> move right inward

            pos -= 1

        return result


if __name__ == "__main__":
    for cls in (SolutionSort, Solution):
        print(cls().sortedSquares([-4, -1, 0, 3, 10]))  # [0, 1, 9, 16, 100]
        print(cls().sortedSquares([-7, -3, 2, 3, 11]))  # [4, 9, 9, 49, 121]
