class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 1:
            return n

        # left[i]: length of longest non-decreasing subarray ending at index i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at index i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing each element nums[i]
        for i in range(n):
            prev_len = left[i - 1] if i > 0 else 0
            next_len = right[i + 1] if i < n - 1 else 0

            # If neighbors allow bridging both sides into one non-decreasing subarray
            if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, prev_len + next_len + 1)
            else:
                # Otherwise, extend either the left or right segment by 1
                ans = max(ans, prev_len + 1, next_len + 1)

        return ans


