class Solution(object):
    def searchInsert(self, nums, target):
        l = 0
        u = len(nums) - 1
        res = len(nums)

        while(l<=u):
            mid = (l+u)//2
            if(nums[mid] >= target):
                res = mid 
                u = mid - 1
            else:
                l = mid + 1
        
        return res