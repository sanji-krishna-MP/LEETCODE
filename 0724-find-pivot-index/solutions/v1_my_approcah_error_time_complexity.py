class Solution(object):
    def pivotIndex(self, nums):
        for i in range(0, len(nums)):
            t1 = 0
            t2 = 0

            for j in range(0, i):
                t1 = t1 + nums[j]

            for k in range(i + 1, len(nums)):
                t2 = t2 + nums[k]

            if t1 == t2:
                return i

        return -1