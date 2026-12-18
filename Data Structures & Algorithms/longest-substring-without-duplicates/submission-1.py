class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        from collections import Counter
        window = Counter()
        l = 0
        size = len(s)
        max_size = 0
        for i in range(size):
            window[s[i]] += 1
            while window[s[i]] > 1:
                window[s[l]] -= 1
                l += 1
            size = i - l + 1
            max_size = max(max_size, size)
        
        return max_size


                