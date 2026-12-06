
class Solution(object):
    def searchRange(self, nums, target):
        n = len(nums)

        # First occurrence (Lower Bound)
        l, u = 0, n - 1
        first = n

        while l <= u:
            mid = (l + u) // 2

            if nums[mid] >= target:
                first = mid
                u = mid - 1
            else:
                l = mid + 1

        # Upper Bound
        l, u = 0, n - 1
        upper = n

        while l <= u:
            mid = (l + u) // 2

            if nums[mid] > target:
                upper = mid
                u = mid - 1
            else:
                l = mid + 1

        # Check whether target exists
        if first == n or nums[first] != target:
            return [-1, -1]

        return [first, upper - 1]
