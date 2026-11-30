class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        stones = 10 
        alice_turn = True 

        while n >= stones:
            n -=stones
            alice_turn = not alice_turn
            stones -=1
        return not alice_turn