class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        n = len(arr)
        prefix = [0] * n

        # Build Prefix Sum array
        prefix[0] = arr[0]

        for i in range(1, n):
            prefix[i] = prefix[i - 1] + arr[i]

        sub_sum = 0

        # Generate odd-length subarrays
        for i in range(n):
            for j in range(i + 1, n + 1, 2):

                if i == 0:
                    sub_sum += prefix[j - 1]
                else:
                    sub_sum += prefix[j - 1] - prefix[i - 1]

        return sub_sum