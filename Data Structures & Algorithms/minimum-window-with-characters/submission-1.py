class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter

        window = Counter()
        tCount = Counter(t)

        have = 0
        need = len(tCount)

        l = 0
        min_size = float("inf")
        best_l = 0
        best_r = 0

        for r in range(len(s)):

            # Expand window
            char = s[r]
            window[char] += 1

            if char in tCount and window[char] == tCount[char]:
                have += 1

            # Shrink while valid
            while have == need:

                size = r - l + 1

                if size < min_size:
                    min_size = size
                    best_l = l
                    best_r = r

                char = s[l]
                window[char] -= 1

                if char in tCount and window[char] < tCount[char]:
                    have -= 1

                l += 1

        if min_size == float("inf"):
            return ""

        return s[best_l:best_r+1]