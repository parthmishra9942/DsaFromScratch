class Solution:
    def kthDistinct(self, arr, k):
        freq = {}

        # Step 1: Count frequency of each element
        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Find elements appearing exactly once
        for num in arr:
            if freq[num] == 1:
                k -= 1

                if k == 0:
                    return num

        return -1