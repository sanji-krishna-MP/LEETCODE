from collections import Counter


class Solution(object):

  def groupAnagrams(self, strs):
    # 1. Pair each word with its sorted Counter signature
    pairs = []
    for s in strs:
      key = tuple(sorted(Counter(s).items()))
      pairs.append((key, s))

    # 2. Sort pairs so all anagrams sit right next to each other
    pairs.sort()

    # 3. Group adjacent items that share the same key
    result = []
    for i in range(len(pairs)):
      if i == 0 or pairs[i][0] != pairs[i - 1][0]:
        result.append([pairs[i][1]])
      else:
        result[-1].append(pairs[i][1])

    return result
