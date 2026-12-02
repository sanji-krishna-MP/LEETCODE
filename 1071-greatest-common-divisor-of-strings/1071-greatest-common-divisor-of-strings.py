class Solution(object):
    def gcdOfStrings(self, str1, str2):
        a = set(str1)
        b = set(str2)
        word = ""
        ans = ""
        v = min(len(str1),len(str2))
        if(a == b):
            for i in range(0,v):
                word = word + str1[i]
                if(str1.count(word) * len(word) == len(str1) and str2.count(word) * len(word) == len(str2)):
                    ans = word
            return ans
        else:
            return ""
