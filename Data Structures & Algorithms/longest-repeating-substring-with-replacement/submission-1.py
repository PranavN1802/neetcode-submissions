class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import Counter
        l = 0
        max_window = 0
        window = Counter()
        max_count = 0
        for r in range(len(s)):
            window[s[r]] += 1
            # Find the most common string
            max_count = max(max_count, window[s[r]])
            # Check the size of the dict values and see if outside the most common it's <= k
            # find window size
            window_size = (r - l + 1)
            while (window_size - k) > max_count:
                window[s[l]] -= 1
                l += 1
                window_size -= 1
            
            max_window = max(max_window, window_size)
        
        return max_window

            
            