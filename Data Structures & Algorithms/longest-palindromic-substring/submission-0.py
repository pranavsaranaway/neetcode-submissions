class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        bestStart = 0
        bestLen = 1

        if n == 0:
            return ""


        for i in range(n-1,-1,-1):
            for j in range(i,n):
                if s[i] == s[j] and (j-i<=2 or dp[i+1][j-1]):
                    dp[i][j] = True
                    
                    currLen = j - i + 1
                    if currLen > bestLen:
                        bestLen = currLen
                        bestStart = i 
        
        return s[bestStart : bestLen+bestStart]
        
