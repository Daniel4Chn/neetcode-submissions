class Solution:
    def countSubstrings(self, s: str) -> int:
        
        # def isPalindrome(s, l, r):
        #     while l < r:
        #         if s[l] != s[r]:
        #             return False
        #         l+=1
        #         r-=1
        #     return True
        # numSubstringPalin = 0
        # for i in range(len(s)):
        #     numSubstringPalin +=1
        #     for j in range(i+1, len(s)): 
        #         if isPalindrome(s, i, j):
        #             numSubstringPalin+=1
        # return numSubstringPalin

        numOfPalin = 1
        for i in range(1, len(s)):
            numOfPalin +=1
            l = i-1
            r = i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                numOfPalin +=1
                l-=1
                r+=1
            
            if s[i-1] == s[i]:
                numOfPalin +=1
                l = i-2
                r = i+1
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    numOfPalin +=1
                    l-=1
                    r+=1
            

            
        
        return numOfPalin



