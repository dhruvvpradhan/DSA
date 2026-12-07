class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:

            if hamsters[i] == '.':
                i += 1
                continue

            # If a bucket is already on the left
            if i > 0 and hamsters[i - 1] == 'B':
                i += 1
                continue

            # Place bucket on the right if possible
            if i + 1 < n and hamsters[i + 1] == '.':
                hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                buckets += 1
                i += 2

            # Otherwise, place bucket on the left
            elif i > 0 and hamsters[i - 1] == '.':
                hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                buckets += 1
                i += 1

            else:
                return -1

        return buckets
