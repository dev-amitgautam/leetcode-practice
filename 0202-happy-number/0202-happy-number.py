class Solution:
    def squareSum(self, num):
        s = 0

        for i in str(num):
            s += int(i) ** 2
        return s

    def isHappy(self, n: int) -> bool:
        slow = n
        fast = n

        while slow != 1:
            slow = self.squareSum(slow)
            fast = self.squareSum(self.squareSum(fast))

            if slow == fast and slow != 1:
                return False
                
        return True