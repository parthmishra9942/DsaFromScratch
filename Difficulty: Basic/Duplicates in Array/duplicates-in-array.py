class Solution:
    def findDuplicates(self, arr):
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        result = []

        for num in arr:
            if freq[num] > 1:
                result.append(num)
                freq[num] = 0

        return result if result else [-1]