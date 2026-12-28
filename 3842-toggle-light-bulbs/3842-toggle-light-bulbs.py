class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        res = set()
        for bulb in bulbs:
        
            if bulb in res:
                res.remove(bulb)
            else:
                res.add(bulb)
        return sorted(res)