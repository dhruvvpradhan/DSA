class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m, n = len(s), len(t)

        # Prefix matching
        left = [n + 1] * (m + 1)
        left[0] = -1

        j = 0

        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1

            if j == n:
                break

            left[i + 1] = j
            j += 1

        # Already a subsequence
        if left[m] != n + 1:
            return True

        # Suffix matching
        right = [-1] * (m + 1)
        right[m] = n

        j = n - 1

        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character
        for i in range(m):
            if left[i] + 1 < right[i + 1]:
                return True

        return False