class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        def shift(c , x):
            return chr(ord(c) + int(x))
        result = list(s)
        for i in range(1,len(s),2):
            result[i] = shift(s[i-1] , s[i])
        return "".join(result)
