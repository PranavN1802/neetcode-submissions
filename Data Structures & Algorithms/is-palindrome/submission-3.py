class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = ""
        s = s.lower()
        for char in s:
            if char.isalnum():
                clean_string += char
        
        return clean_string == clean_string[::-1]