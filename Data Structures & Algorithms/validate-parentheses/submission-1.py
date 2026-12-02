class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {'}': '{', ']': '[', ')': '('}
        for c in s:
            if c=="{" or c =="[" or c=="(":
                stack.append(c)
            else:
                if not stack:
                    return False
                p = stack.pop()
                if p != mapping[c]:
                    return False
        return len(stack) == 0