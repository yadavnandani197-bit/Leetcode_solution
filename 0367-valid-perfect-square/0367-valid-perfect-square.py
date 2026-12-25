class Solution(object):
    def isPerfectSquare(self, num):
        sq = 1
        while num > 0:
            num = num - sq
            sq = sq + 2
        return num == 0
        