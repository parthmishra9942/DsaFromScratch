
class Solution:
    def mergeOverlap(self, arr):
        arr.sort()

        ans = []

        for start, end in arr:
            if not ans or start > ans[-1][1]:
                ans.append([start, end])
            else:
                ans[-1][1] = max(ans[-1][1], end)

        return ans
