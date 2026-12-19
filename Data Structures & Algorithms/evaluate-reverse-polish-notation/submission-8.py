class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for item in tokens:
            if item in "+-*/":
                n2 = int(stack.pop())
                n1 = int(stack.pop())
                if item == "+":
                    result = (n1 + n2)
                elif item == "-":
                    result = (n1 - n2)
                elif item == "*":
                    result = int(n1 * n2)
                elif item == "/":
                    result = int(n1 / n2)
                stack.append(result)
            else:
                stack.append(item)
        
        return int(stack[0])