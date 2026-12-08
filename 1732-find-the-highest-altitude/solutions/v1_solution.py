class Solution(object):
    def largestAltitude(self, gain):
        arr = [0] * len(gain)
        arr[0] = gain[0]

        for i in range(1, len(gain)):
            arr[i] = gain[i] + arr[i - 1]

        arr.insert(0, 0)

        return max(arr)