class Solution(object):
    def pivotIndex(self, nums):
        total = sum(nums)
        l  = 0 
        for i in range(0,len(nums)):
            r = total - l - nums[i]
            if(l == r):
                return i
            else:
                l = l + nums[i]
        return -1