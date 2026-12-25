
class Solution:
    def longestConsecutive(self, arr):
        s = set(arr)
        longest = 0

        for num in s:
            # Start counting only if num is the beginning
            if num - 1 not in s:
                count = 1
                curr = num

                while curr + 1 in s:
                    curr += 1
                    count += 1

                longest = max(longest, count)

        return longest
