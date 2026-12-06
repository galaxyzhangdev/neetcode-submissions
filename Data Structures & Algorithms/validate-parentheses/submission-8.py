class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for c in s:
            if c in pairs: # a closing bracket
                if not stack: # empty list
                    return False
                if stack[-1] != pairs[c]: # wrong type 
                    return False
                stack.pop()
            else:
                stack.append(c)
        return not stack