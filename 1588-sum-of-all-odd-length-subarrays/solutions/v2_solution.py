class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        sub_sum = 0

        for i in range(0, len(arr)):
            for j in range(i + 1, len(arr) + 1, 2):
                sub_sum = sub_sum + sum(arr[i:j])

        return sub_sum