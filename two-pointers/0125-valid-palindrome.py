"""
LeetCode 125. Valid Palindrome (Easy)
https://leetcode.com/problems/valid-palindrome/
Day 3 - Two Pointers (opposite ends) - 2026-12-14

Idea: lowercase and keep only letters/digits, then put one pointer at
each end and walk them toward the middle. Any mismatch -> False.
If the pointers meet without a mismatch -> True.

Syntax notes:
- "".join(ch.lower() for ch in s if ch.isalnum())  -> clean + lowercase in one pass
  (order doesn't matter: .isalnum() treats "A" and "a" the same)
- Slicing (s[2:5]) only takes a continuous chunk, so it can't filter characters.
- Strings are immutable: build a list/generator and join once instead of +=.

Shortcut (fine to know, but practice the pointers): return clean == clean[::-1]
Bonus O(1) space: run the pointers on the original s and skip non-alnum chars.

Time:  O(n)
Space: O(n)   - the cleaned string
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(ch.lower() for ch in s if ch.isalnum())

        left, right = 0, len(clean) - 1
        while left < right:
            if clean[left] != clean[right]:
                return False
            left += 1
            right -= 1

        return True


if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome("A man, a plan, a canal: Panama"))  # True
    print(s.isPalindrome("race a car"))                      # False
    print(s.isPalindrome(" "))                               # True
