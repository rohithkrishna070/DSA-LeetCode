class Solution(object):
    def isValid(self, s):
        if len(s) % 2 != 0:
            return False

        stack = []
        pairs = {'(': ')', '{': '}', '[': ']'}

        for i in s:
            if i in pairs:
                stack.append(i)
            else:
                if not stack:
                    return False

                if pairs[stack[-1]] == i:
                    stack.pop()
                else:
                    return False

        return not stack