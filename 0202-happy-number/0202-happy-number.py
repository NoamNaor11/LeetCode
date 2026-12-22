class Solution:
    def isHappy(self, n: int) -> bool:
        """
        temp = str(n)
        n = str(n)
        seen = {n}
        while n != '1':
            arr = []
            for i in range(len(n)):
                arr.append(n[i])
                arr[i] = str(int(arr[i]) * int(arr[i]))
            n = 0
            for i in range(len(arr)):
                n += int(arr[i])
            n = str(n)
            if n in seen:
                return False
            seen.add(n)
        return True
        """
        def next_num(num: str) -> str:
            total = 0
            for ch in num:
                total += int(ch) ** 2
            return str(total)
        # initializing the 'turtle and bunny' components
        slow = str(n)
        fast = next_num(slow)
        # running the loop
        while fast != '1' and slow != fast:
            slow = next_num(slow)
            fast = next_num(next_num(fast))
        return fast == '1'