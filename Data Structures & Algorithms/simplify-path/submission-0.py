class Solution:
    def simplifyPath(self, path: str) -> str:
        # Don't push slashes at all. The stack holds only folder names, 
        # and your "/" +  "/".join(stack) puts the slashes back at the end.

        stack = []
        for word in path.split("/"): # we do this to split at every /
            if word == "" or word == ".":
                pass
            elif word == "..":
                if stack: #if the stack is not empty
                    stack.pop()
            else:
                stack.append(word)
        
        return "/" + "/".join(stack)

        