class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        char_dict = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for char in s:
            if char in "({[":
                stack.append(char)
            else:
                val = char_dict[char]
                if not stack:
                    return False
                if val != stack.pop():
                    return False

        if stack:
            return False    
        return True
                    