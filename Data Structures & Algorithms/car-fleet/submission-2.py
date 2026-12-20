class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        import math
        cars = list(zip(position,speed))
        cars = sorted(cars, key = lambda x:x[0], reverse = True)
        stack = []
        for pos, v in cars:
            time = ((target - pos) / v)
            if not stack or time > stack[-1]:
                stack.append(time)
                
        return len(stack)