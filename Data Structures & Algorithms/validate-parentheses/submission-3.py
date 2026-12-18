class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valids = {"{" : "}",
                    "(" : ")",
                    "[" : "]"}
        for sign in s:
            if sign in valids:
                stack.append(sign)
            elif sign in valids.values():
                if stack and valids[stack[-1]] == sign:
                    stack.pop()
                else:
                    return False
        return len(stack) == 0     
        

        