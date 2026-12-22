
class Solution:
    def anagrams(self, arr):
        groups = {}

        for word in arr:
            key = ''.join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())
