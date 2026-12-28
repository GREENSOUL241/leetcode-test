class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -2147483648 and divisor == -1:
            return 2147483647

        negative = (dividend < 0) != (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)
        result = 0

        while a >= b:
            temp = b
            count = 1

            while a >= (temp << 1):
                temp <<= 1
                count <<= 1

            a -= temp
            result += count

        if negative:
            return -result

        return result