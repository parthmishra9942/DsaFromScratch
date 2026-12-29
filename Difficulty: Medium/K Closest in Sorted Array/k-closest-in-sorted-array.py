class Solution:
    def findKClosest(self, arr, k, x):
        arr = [num for num in arr if num != x]

        arr.sort(key=lambda num: (abs(num - x), -num))

        return arr[:k]