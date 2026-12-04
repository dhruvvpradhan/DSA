class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        if len(s) == 1:
            return 0
        for i in range(len(s)-1):
            if s[i] == s[(i+1) * -1]:
                return i 
        return -1
     


        