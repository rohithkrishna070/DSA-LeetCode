class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        for i in range(n):
            if nums[i] < 0:
                nums[i] = nums[i] * -1
            else:
                nums[i] = nums[i]
        nums.sort()
        return nums[n-1]*nums[n-2]*100000
