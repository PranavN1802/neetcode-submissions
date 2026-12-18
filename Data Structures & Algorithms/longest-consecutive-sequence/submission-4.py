class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nSet = set(nums)
        max_count = 0

        for item in nums:
            if item-1 not in nSet:
                temp = item
                counter = 0
                while temp in nSet:
                    temp += 1
                    counter += 1
                max_count = max(max_count, counter)
        
        return max_count