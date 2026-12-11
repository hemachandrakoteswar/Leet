class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.strip().lower()
        s = s.translate(str.maketrans("", "", string.punctuation + " "))
        rev = s[::-1]
        if rev == s:
            return True 
        else :
            return False