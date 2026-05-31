class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        num = n
        while num != 1:
            s = 0
            while num > 0:
                s = s + pow((num % 10), 2)
                num = num // 10
            num = s
            if num in seen:
                return False
            else:
                seen.add(num)

        return True