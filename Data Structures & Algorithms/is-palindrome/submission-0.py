class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isalnu(ch):
            return(('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9'))
        
        l = 0
        r = len(s)-1

        while l<r:
            while l<r and not isalnu(s[l]):
                l=l+1
            while l<r and not isalnu(s[r]):
                r=r-1
            if s[l].lower() != s[r].lower():
                return False
            l=l+1
            r=r-1
        return True