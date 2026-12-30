
class Solution:
    def kthDistinct(self, arr, k):

        # Step 1: Count frequency
        freq = {}

        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        # Step 2: Find distinct strings
        for s in arr:
            if freq[s] == 1:
                k -= 1

                if k == 0:
                    return s

        # Step 3: If kth distinct not found
        return ""
