class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = s.lower()
        c = ""
        for i in a:
            if i  in "0123456789qazwsxedcrfvtgbyhnujmikolp":
                c += i
        d = c[::-1]
        if d == c:
            return True
        else:
            return False
        
        