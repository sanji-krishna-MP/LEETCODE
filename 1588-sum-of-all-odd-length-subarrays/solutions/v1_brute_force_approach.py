class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        t = 0
        for i in range(0,len(arr)):
            for j in range(i+1,len(arr) + 1):
                v = len(arr[i:j])
                if(v % 2 != 0):
                    t = t + sum(arr[i:j])
        
        return t

        