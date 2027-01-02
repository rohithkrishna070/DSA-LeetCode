class Solution(object):
    def restoreIpAddresses(self, s):
        ans = []

        def backtrack(index, path):
            # Exactly 4 parts
            if len(path) == 4:
                if index == len(s):
                    ans.append(".".join(path))
                return
            for length in range(1, 4):
                part = s[index:index + length]
                if len(part) != length:
                    break
                if len(part) > 1 and part[0] == '0':
                    break
                if int(part) > 255:
                    continue
                path.append(part)
                backtrack(index + length, path)
                path.pop()
        backtrack(0, [])
        return ans