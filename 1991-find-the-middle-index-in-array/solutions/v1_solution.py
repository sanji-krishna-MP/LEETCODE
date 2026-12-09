class Solution(object):
    def findMiddleIndex(self, nums):
        #prefix sum based question
        #formulae to be used t = r + l + c (r = t - l - c)

        l = 0
        t = sum(nums)
        for i in range(0,len(nums)):
            r = t - l - nums[i]
            if(l == r):
                return i
            else:
                l = l + nums[i]
        return -1
            
        