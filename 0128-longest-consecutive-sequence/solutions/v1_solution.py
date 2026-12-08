class Solution:
    def longestConsecutive(self, nums):

        s = set(nums)
        longest = 0

        for num in s:

            if num - 1 not in s:

                length = 1

                while num + 1 in s:
                    num += 1
                    length += 1

                longest = max(longest, length)

        return longest
        