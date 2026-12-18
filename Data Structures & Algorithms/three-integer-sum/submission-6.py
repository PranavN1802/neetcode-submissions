class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        solutions = []
        numsL = len(nums)
        for i in range(numsL-2):
            l = i+1
            r = numsL-1
            if nums[r] < 0:
                    break
            if nums[i] > 0:
                break

            while l < r:               
                total = nums[i] + nums[l] + nums[r]
                if total == 0:
                    if [nums[i],nums[l],nums[r]] not in solutions:
                        solutions.append([nums[i],nums[l],nums[r]])
                if total < 0:
                    l += 1
                else:
                    r -= 1
        
        return solutions

