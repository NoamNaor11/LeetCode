class Solution:
    def isValid(self, s: str) -> bool:
        s_stack = []
        for i in range(len(s)):
            # Check if the current character is a closing bracket and matches the top of the stack
            if    (len(s_stack) > 0 and
                  ((s[i] == ')' and s_stack[-1] == '(')
                or (s[i] == ']' and s_stack[-1] == '[')
                or (s[i] == '}' and s_stack[-1] == '{'))):
                s_stack.pop()
            # If the current character is an opening bracket, push it onto the stack
            elif  s[i] == '(' or s[i] == '[' or s[i] == '{':
                s_stack.append(s[i])
            # Else: the current character is a closing bracket that doesn't match the top of the stack
            else:
                return False
        # If the stack is empty, all brackets were matched correctly
        if len(s_stack) == 0:
            return True
        # If the stack is not empty, there are unmatched opening brackets
        return False