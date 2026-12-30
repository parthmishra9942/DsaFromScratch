
class Solution:
    def canPairs(self, arr, k):
        if len(arr) % 2 != 0:
            return False

        freq = [0] * k

        for num in arr:
            rem = num % k
            freq[rem] += 1

        for r in range(k):

            if r == 0:
                if freq[r] % 2 != 0:
                    return False

            elif 2 * r == k:
                if freq[r] % 2 != 0:
                    return False

            elif freq[r] != freq[k - r]:
                return False

        return True
