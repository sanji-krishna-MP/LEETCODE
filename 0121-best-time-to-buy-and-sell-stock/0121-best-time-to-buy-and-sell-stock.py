import math

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minprice = math.inf
        maxprofit = 0

        for i in prices:
            if(i<minprice):
                minprice = i
            if(maxprofit < i-minprice):
                maxprofit = i-minprice
        return maxprofit
