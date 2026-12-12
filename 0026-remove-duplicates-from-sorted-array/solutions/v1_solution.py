class Solution(object):
    def removeDuplicates(self, nums):
        a = list(set(nums))
        a.sort()
        nums[:] = a