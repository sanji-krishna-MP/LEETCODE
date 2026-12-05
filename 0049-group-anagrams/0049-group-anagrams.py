from collections import Counter

class Solution(object):
    def groupAnagrams(self, strs):
        result = []
        seen = set()  # Change 1: set instead of list for O(1) lookup
        counters = [Counter(s) for s in strs]  # Change 2: compute Counter once
        
        for i in range(0, len(strs)):
            if strs[i] not in seen:
                e = []
                seen.add(strs[i])
                e.append(strs[i])
                for j in range(i + 1, len(strs)):
                    if counters[i] == counters[j]:
                        seen.add(strs[j])
                        e.append(strs[j])
                result.append(e)
        return result
