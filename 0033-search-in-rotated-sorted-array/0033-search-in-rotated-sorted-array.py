class Solution(object):
    def search(self, nums, target):
        l = 0
        h = len(nums) - 1
        
        while l <= h:
            mid = (l + h) // 2
            
            if nums[mid] == target:
                return mid
            
            # Left half is sorted (use >= to handle the 2-element case)
            if nums[mid] >= nums[l]:
                if nums[l] <= target <= nums[mid]:
                    h = mid - 1
                else:
                    l = mid + 1
            # Right half is sorted
            else:
                if nums[mid] <= target <= nums[h]:
                    l = mid + 1
                else:
                    h = mid - 1
                    
        return -1
