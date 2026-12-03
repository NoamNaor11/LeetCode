class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        O(N) memory and O(N) time.

        s_list = []
        for i in range(len(s)):
            if s[i].isalnum():
                s_list.append(s[i].lower())
        x = 0
        y = len(s_list) - 1
        
        while x < y:
            if s_list[x] != s_list[y]:
                return False
            x += 1
            y -= 1
        return True
        """
        """
        O(1) Memory, O(N) time.
        """

        x = 0
        y = len(s) - 1
       
        while x < y:
            # Skipping non-alphanumeric characters.
            while (1):
                # A case which we have all non-alphanumeric characters, or only one alphanumeric char,
                # we'll return true.
                if x == y:
                    return True
                if not s[x].isalnum():
                    x += 1
                else:
                    break
            while (1):
                if not s[y].isalnum():
                    y -= 1
                else:
                    break
            # s[x] and s[y] both are a digit or a number, let's compare:
            if s[x].lower() != s[y].lower():
                return False
            x += 1
            y -= 1
        return True