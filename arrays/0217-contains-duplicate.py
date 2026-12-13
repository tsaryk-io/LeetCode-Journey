"""
LeetCode 217. Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/
Day 2 - Arrays & Hashing - 2026-12-13

Idea: walk through nums once, keeping a set of values already seen.
If the current value is already in the set, it's a duplicate -> True.
Otherwise add it. If the loop finishes, every value was distinct -> False.

Why a set and not a list? `x in list` scans every element (O(n)),
which would make the whole solution O(n^2). `x in set` is O(1) on average.

Time:  O(n)   - one pass, can stop early at the first duplicate
Space: O(n)   - the set can hold up to n values

One-liner alternative (a set drops duplicates, so a shorter set means
something repeated; always processes the whole array, no early exit):
    return len(set(nums)) != len(nums)

Related concept: a Bloom filter is a memory-efficient, probabilistic
version of this "have I seen it?" set - it can give false positives
but never false negatives, so it's not used when the answer must be exact.
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False

        # One-liner:
        # return len(set(nums)) != len(nums)


if __name__ == "__main__":
    s = Solution()
    print(s.containsDuplicate([1, 2, 3, 1]))                    # True
    print(s.containsDuplicate([1, 2, 3, 4]))                    # False
    print(s.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # True
