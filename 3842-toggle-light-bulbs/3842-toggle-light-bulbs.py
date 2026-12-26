class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans = set()
        
        for i in bulbs:
            if i in ans:
                ans.remove(i)
            else:
                ans.add(i)
        return sorted(ans)
        
                 
        