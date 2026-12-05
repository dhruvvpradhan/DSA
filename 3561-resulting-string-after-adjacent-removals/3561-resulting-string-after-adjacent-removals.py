class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for ch in s:
            if stack:
                prev = stack[-1]

                if (abs(ord(ch)-ord(prev))== 1 or abs(ord(ch)- ord(prev))== 25):
                    stack.pop()
                    continue
            stack.append(ch)
        return "".join(stack)