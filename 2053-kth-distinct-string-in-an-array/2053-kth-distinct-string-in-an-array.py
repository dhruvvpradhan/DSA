class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        l = {}
        for ch in arr:
            if ch not in l:
                l[ch] = 1 
            else:
                l[ch] +=1
        for ch in arr:
            if l[ch] == 1:
                k-=1

                if k == 0:
                    return ch
        return ""

            
        
        