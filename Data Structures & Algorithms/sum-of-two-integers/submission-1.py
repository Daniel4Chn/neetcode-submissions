class Solution:
    def getSum(self, a: int, b: int) -> int:
        return a + b
        newInt = 0
        carryValue = 0
        offset = 0
        while a or b or carryValue:
            lastBitA = a & 1
            lastBitB = b & 1
            
            bitSum = lastBitA ^ lastBitB ^ carryValue
            carryValue = (lastBitA & lastBitB) | carryValue & (lastBitA ^ lastBitB)
            
            if bitSum == 1:
                newInt = newInt | 1 << offset
            a = a >> 1
            b = b >> 1
            offset+=1
        return newInt
        
            