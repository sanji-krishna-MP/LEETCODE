class Solution(object):
    def subarraySum(self, nums, k):
        mp = {0:1}
        prefix_sum = 0
        count = 0

        for i in range(len(nums)):
            prefix_sum += nums[i]
            required = prefix_sum - k

            if required in mp:
                count += mp[required]
            
            mp[prefix_sum] = mp.get(prefix_sum, 0) + 1

        return count
        
        