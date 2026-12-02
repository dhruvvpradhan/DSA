class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        parent = list(range(len(s)))

        # Find the representative of a group
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Connect two groups
        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Step 1: Connect indices
        for i, j in pairs:
            union(i, j)

        # Step 2: Group indices
        groups = {}

        for i in range(len(s)):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Sort characters within each group
        result = list(s)

        for indices in groups.values():

            chars = sorted(result[i] for i in indices)
            indices.sort()

            # Step 4: Put smallest characters at smallest indices
            for i, ch in zip(indices, chars):
                result[i] = ch

        return "".join(result)


        
        