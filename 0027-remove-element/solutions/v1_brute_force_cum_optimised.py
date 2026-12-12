class Solution(object):
    def removeElement(self, nums, val):
        c = nums.count(val)
        a = nums[:]
        for i in range(0, c):
            a.remove(val)

        nums[:] = a
        return len(nums)
