class Solution(object):
    def mergeAlternately(self, word1, word2):
        l1 = len(word1)
        l2 = len(word2)
        v = min(l1,l2)

        n = ""
        for i in range(0,v):
            n = n + word1[i]
            for j in range(i,i+1):
                n = n + word2[i]

        if(l1 > l2):
            w = word1[v::]
            n = n + w
        else:
            w = word2[v::]
            n = n + w   

        return n



        