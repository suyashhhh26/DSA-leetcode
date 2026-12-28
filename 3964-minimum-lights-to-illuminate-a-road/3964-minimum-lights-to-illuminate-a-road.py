class Solution:
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb ranges
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Calculate coverage using prefix sum
        for i in range(1, n):
            diff[i] += diff[i - 1]

        # Step 3: Greedy placement of additional bulbs
        ans = 0
        i = 0

        while i < n:
            if diff[i] > 0:
                i += 1
            else:
                ans += 1

                # Place bulb at i + 1
                # It covers i, i+1, i+2
                i += 3

        return ans