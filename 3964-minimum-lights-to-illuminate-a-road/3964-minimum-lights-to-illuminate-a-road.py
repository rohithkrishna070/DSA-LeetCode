class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        covered = 0
        gap = 0

        for i in range(n):
            covered += diff[i]

            if covered == 0:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0

        ans += (gap + 2) // 3

        return ans