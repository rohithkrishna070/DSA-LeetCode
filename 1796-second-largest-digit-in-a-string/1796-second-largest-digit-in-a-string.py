class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        ans = []
        for i in s:
            if i.isdigit():
                ans.append(int(i))
        ans = list(set(ans))
        if len(ans) < 2:
            return -1
        m = max(ans)
        ans.remove(m)
        return max(ans)
