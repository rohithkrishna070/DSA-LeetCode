class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans = {}
        n = len(bulbs)
        for i in range(n):
            if bulbs[i] not in ans:
                ans[bulbs[i]] = True
            else:
                del ans[bulbs[i]]
        return sorted(ans.keys())
        
                 
        