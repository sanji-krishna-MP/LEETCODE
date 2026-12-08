class Solution(object):
    def runningSum(self, nums):
        arr = [0] * len(nums)
        for i in range(0,len(nums)):
            if(i == 0): #it is a first index and first number
                arr[0] = nums[0]
            else:
                arr[i] = arr[i-1] + nums[i]
        return arr