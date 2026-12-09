class Solution:
    def isHappy(self, n: int) -> bool:

        def get_next(n):
            sum = 0

            while n > 0:
                digit = n % 10
                sum += (digit * digit)
                n //= 10
            return sum

        
        slow, fast = n, get_next(n)

        while fast != 1 and fast != slow:
            slow = get_next(slow)
            fast = get_next(get_next(fast))

        return fast == 1
        