class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        size = len(numbers)
        left = 0
        right = size-1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left+1,right+1]
            if total < target:
                left += 1
            else:
                right -= 1
        
