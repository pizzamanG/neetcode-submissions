class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = ''.join([i for i in s.strip().lower().replace(' ',"") if i.isalnum()])

        print(s)
        if s == s[::-1]:
            return True
        return False
        