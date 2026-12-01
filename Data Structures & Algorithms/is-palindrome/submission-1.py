import string 

class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''.join(c.lower() for c in s if c.isalnum())
        q = len(clean)-1
        p = 0 
        while p <= q:
            if clean[p] != clean[q]:
                return False
            p = p + 1
            q = q - 1 

        return True
