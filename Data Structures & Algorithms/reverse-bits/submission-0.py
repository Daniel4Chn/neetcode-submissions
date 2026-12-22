class Solution:
    def reverseBits(self, n: int) -> int:
        #initial approach would to start from 2^32 and then decrement down and find the number in bit format and then putting that in the start, running a for loop and building the reversed version of it within a 32 bit range

        startInt = 2 ** 32
        bitRepresentation = ""
        while n > 0:
            if startInt > n:
                bitRepresentation+="0"
                startInt = startInt//2
            else:
                bitRepresentation+="1"
                n-=startInt
                startInt = startInt//2
        totalNum = 0
        for i in range(len(bitRepresentation)-1,-1,-1):
            
            totalNum += int(bitRepresentation[i]) * (2**(i-1))
            
            
        return int(totalNum)