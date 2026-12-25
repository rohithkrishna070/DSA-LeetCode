class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        ans = 0
        n = len(height)
        leftmax = [0] * n
        rightmax = [0] * n
        leftmax[0] = height[0]
        for i in range(0,n):
            leftmax[i] = max(leftmax[i-1],height[i])
        rightmax[n-1] = height[n-1]
        for i in range(n-2,-1,-1):
            rightmax[i] = max(rightmax[i+1],height[i])
        for i in range(n):
            water = min(leftmax[i],rightmax[i]) - height[i]
            ans += water
        return ans
        
        
