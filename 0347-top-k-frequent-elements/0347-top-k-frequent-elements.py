class Solution(object):
    def topKFrequent(self, nums, k):
        arr = []
        r = []
        s = set(nums)
        for i in s:
            v = nums.count(i)
            arr.append([v,i])
        
        arr.sort(reverse = True)
        for i in range(0 , k):
            r.append(arr[i][1])
        return r


        