class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0] * (n+1)
        for i in range(n+1):
            value = i
            res = 0
            while value > 0:
                value = value & (value-1)
                res += 1
            output[i] = res
        return output