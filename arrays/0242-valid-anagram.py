"""
LeetCode 242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/
Day 2 - Arrays & Hashing - 2026-12-13

Idea: if the lengths differ, they can't be anagrams. Otherwise build a
dictionary of letter -> count from s. Then walk through t and subtract:
if a letter of t isn't in the dictionary (never there, or already used
up), return False. Delete a letter once its count hits 0, so at the end
an empty dictionary means every letter matched -> anagram.

Syntax notes:
- count.get(ch, 0) + 1  -> current count, or 0 if the letter is new, plus 1
- del count[ch]         -> removes the key from the dictionary

Gotcha: always create the dictionary (count = {}) before using it.
LeetCode pre-imports itertools.count, so forgetting it gives a confusing
"AttributeError: 'itertools.count' has no attribute 'get'".

Time:  O(n)
Space: O(1)   - at most 26 keys for lowercase English letters
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}  # letter -> number of times it appears in s
        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        for ch in t:
            if ch not in count:
                return False
            count[ch] -= 1
            if count[ch] == 0:
                del count[ch]

        return len(count) == 0


if __name__ == "__main__":
    s = Solution()
    print(s.isAnagram("anagram", "nagaram"))  # True
    print(s.isAnagram("rat", "car"))          # False
    print(s.isAnagram("aab", "aba"))          # True
