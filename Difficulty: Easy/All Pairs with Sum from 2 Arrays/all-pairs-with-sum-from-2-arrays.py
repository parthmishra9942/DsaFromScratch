
class Solution:
    def allPairs(self, target, a, b):
        freq = {}

        for num in b:
            freq[num] = freq.get(num, 0) + 1

        ans = []

        for num in a:
            complement = target - num

            if complement in freq:
                for i in range(freq[complement]):
                    ans.append([num, complement])

        ans.sort()

        return ans
