class Solution:
    def isPalindrome(self, x: int) -> bool:
        rev = 0
        s=x
        if x<0:
            return False
        while(x > 0):
            a = x % 10
            rev = rev * 10 + a
            x = x // 10
        if rev==s:
            return True
        else:
            return False

        
