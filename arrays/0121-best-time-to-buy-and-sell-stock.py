"""
LeetCode 121. Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Day 1 - Arrays - 2026-12-12

Idea: traverse prices once. Track the lowest price seen so far
(curr_min) - the best day to have bought - and at each day compute
the profit if we sold today (price - curr_min). Keep the best profit.

Why not max(prices) - min(prices)? It ignores order: the max may come
before the min (e.g. [7, 6, 4, 3, 1]), and you must buy before you sell.

Time:  O(n)   - one pass
Space: O(1)   - two variables
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr_min = prices[0]
        max_profit = 0

        for price in prices:
            if price < curr_min:            # cheaper day to buy
                curr_min = price

            curr_profit = price - curr_min  # profit if sold today
            if curr_profit > max_profit:
                max_profit = curr_profit

        return max_profit


if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))  # 5
    print(s.maxProfit([7, 6, 4, 3, 1]))     # 0
