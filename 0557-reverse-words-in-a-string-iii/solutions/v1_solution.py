class Solution(object):
    def reverseWords(self, s):
        s = s.split(" ")
        arr = []
        for i in range(len(s)):
            arr.append(s[i][::-1])
            if i != len(s) - 1:
                arr.append(" ")
        return "".join(arr)
