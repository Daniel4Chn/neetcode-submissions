class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF 
        MAX_INT = 0x7FFFFFFF
        newInt = 0
        carryValue = 0
        
        for offset in range(32):
            lastBitA = a & 1
            lastBitB = b & 1
            
            bitSum = lastBitA ^ lastBitB ^ carryValue
            carryValue = (lastBitA & lastBitB) | carryValue & (lastBitA ^ lastBitB)
            
            if bitSum == 1:
                newInt = newInt | 1 << offset
            a = a >> 1
            b = b >> 1
            offset+=1
        if newInt <= MAX_INT:
            return newInt
        else:
            return ~(newInt ^ MASK)
        
            