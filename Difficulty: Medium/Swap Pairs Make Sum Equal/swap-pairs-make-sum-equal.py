class Solution:
    def findSwapValues(self, a, b):
        sumA = sum(a)
        sumB = sum(b)

        diff = sumA - sumB

        if diff % 2 != 0:
            return False

        target = diff // 2

        st = set(a)

        for y in b:
            x = y + target

            if x in st:
                return True

        return False