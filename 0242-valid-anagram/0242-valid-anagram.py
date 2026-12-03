class Solution(object):
    def isAnagram(self, s, t):
        a = set(s) 
        b = set(t)
        flag = 0
        if(a == b):
            for i in a:
                if(s.count(i) == t.count(i)):
                    flag = 0
                else:
                    flag = 1
                    break
        else:
            return False

        if(flag == 0):
            return True
        else:
            return False
        
        