class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        r = []
        m = max(candies)
        for i in candies:
            v = i + extraCandies
            if(v>=m):
                r.append(True)
            else:
                r.append(False)
        return r

        