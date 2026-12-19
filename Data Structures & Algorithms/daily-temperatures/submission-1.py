class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for index, val in enumerate(temperatures):
            if not stack:
                stack.append(index)
            else:
                while stack and val > temperatures[stack[-1]]:
                    popped_val = stack.pop()
                    print(popped_val)
                    result[popped_val] = (index - popped_val)
                stack.append(index)
            
        return result

