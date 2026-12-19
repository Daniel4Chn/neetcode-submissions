class Solution:
    def hammingWeight(self, n: int) -> int:
        currentInt = 2**32
        binaryRepresentation = "0"
        res = n
        while res > 0:
            if currentInt > res:
                currentInt = currentInt//2
                binaryRepresentation+="0"
            else:
                res = res - currentInt
                binaryRepresentation+="1"
                currentInt = currentInt//2
        numOf1 = 0
        for elem in binaryRepresentation:
            if elem == "1":
                numOf1 += 1
        return numOf1 