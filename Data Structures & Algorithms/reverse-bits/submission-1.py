class Solution:
    def reverseBits(self, n: int) -> int:
        #initial approach would to start from 2^32 and then decrement down and find the number in bit format and then putting that in the start, running a for loop and building the reversed version of it within a 32 bit range

        res = 0
        for i in range(32):
            value = (n >> i) & 1
            if value == 1:
                res += (2**(31-i)) * value
        return res