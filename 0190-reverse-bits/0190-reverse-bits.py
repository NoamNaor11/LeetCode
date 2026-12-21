class Solution:
    def reverseBits(self, n: int) -> int:
        reverse_n = 0
        for i in range(32):
            reverse_n <<= 1
            # bitwise +
            reverse_n += (1 & n)
            n >>= 1
        return reverse_n