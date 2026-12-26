
class Solution:
    def firstNonRepeating(self, arr):
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        for num in arr:
            if freq[num] == 1:
                return num

        return 0
