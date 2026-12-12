
class Solution:
    def sortByFreq(self, arr):
        freq = {}

        # Count frequency of each element
        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        # Sort using frequency (descending), value (ascending)
        arr.sort(key=lambda x: (-freq[x], x))

        return arr
